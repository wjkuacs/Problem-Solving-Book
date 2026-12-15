"""Offline Windows OCR fallback for PDF pages or one image, with draft text and source images."""
import argparse
from contextlib import nullcontext
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time

import fitz

VERSION = 1


def parse_pages(spec, maximum):
    pages = set()
    for piece in spec.split(','):
        bounds = piece.strip().split('-')
        if len(bounds) == 1 and bounds[0].isdigit():
            pages.add(int(bounds[0]))
        elif len(bounds) == 2 and all(x.isdigit() for x in bounds):
            first, last = map(int, bounds)
            if first > last:
                raise ValueError(f'Invalid page range: {piece}')
            pages.update(range(first, last + 1))
        else:
            raise ValueError(f'Invalid page specification: {piece}')
    if not pages or min(pages) < 1 or max(pages) > maximum:
        raise ValueError(f'Pages must lie between 1 and {maximum}')
    return sorted(pages)


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument('--pdf', type=Path)
    inputs.add_argument('--image', type=Path, help='single image; no PDF page selection')
    parser.add_argument('--pages', help='1-based PDF pages, e.g. 186-188,200')
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--language', default='zh-Hans-CN')
    parser.add_argument('--scale', type=float, default=2.0)
    args = parser.parse_args()
    if args.pdf and not args.pages:
        parser.error('--pages is required with --pdf')
    if args.image and args.pages:
        parser.error('--pages cannot be used with --image')
    if args.image and args.scale != 2.0:
        parser.error('--scale is for PDF rendering only')
    if not 0.5 <= args.scale <= 4:
        parser.error('--scale must be between 0.5 and 4')
    source = (args.pdf or args.image).resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    source_hash = sha256(source)
    script = Path(__file__).with_name('recognize.ps1').resolve()
    powershell = Path(r'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe')
    if not powershell.exists():
        raise RuntimeError('Windows PowerShell 5.1 is required')
    stats = {'success': 0, 'cached': 0, 'failed': 0}
    with (fitz.open(source) if args.pdf else nullcontext(None)) as document:
        pages = parse_pages(args.pages, len(document)) if document is not None else [1]
        for number in pages:
            stem = f'page_{number:04d}'
            png, md, meta = (output / f'{stem}{suffix}' for suffix in ('.png', '.md', '.json'))
            key = {'source_sha256': source_hash, 'page': number, 'scale': args.scale if args.pdf else 1.0,
                   'language': args.language, 'engine': 'Windows.Media.Ocr', 'script_version': VERSION}
            if args.image:
                key['source_type'] = 'image'
            if not meta.exists() and (png.exists() or md.exists()):
                raise RuntimeError(f'Existing files for {stem} have no metadata; choose a new output directory.')
            if meta.exists():
                previous = json.loads(meta.read_text(encoding='utf-8'))
                if previous.get('key') != key:
                    raise RuntimeError(f'Cache parameters differ for {stem}; choose a new output directory.')
                if previous.get('status') == 'success' and png.is_file() and md.is_file():
                    stats['cached'] += 1
                    continue
                if previous.get('status') == 'success' or md.exists():
                    raise RuntimeError(f'Incomplete or potentially edited output for {stem}; choose a new output directory.')
            started = time.monotonic()
            try:
                pix = (document[number - 1].get_pixmap(matrix=fitz.Matrix(args.scale, args.scale), alpha=False)
                       if document is not None else fitz.Pixmap(str(source)))
                if max(pix.width, pix.height) > 10000:
                    raise ValueError('Rendered image exceeds Windows OCR maximum; reduce --scale.')
                pix.save(str(png))
                cmd = [str(powershell), '-NoProfile', '-NonInteractive', '-ExecutionPolicy', 'Bypass',
                       '-File', str(script), '-ImagePath', str(png), '-Language', args.language]
                result = subprocess.run(cmd, capture_output=True, timeout=180)
                if result.returncode:
                    raise RuntimeError(result.stderr.decode('utf-8', errors='replace')[-3000:])
                response = json.loads(result.stdout.decode('utf-8-sig'))
                lines = [item['text'] for item in response.get('lines', []) if item.get('text', '').strip()]
                if not lines:
                    raise ValueError('OCR returned no text; page must be inspected manually.')
                # Windows inserts whitespace between Chinese characters; retain original text in JSON.
                cleaned = [re.sub(r'(?<=[\u3400-\u9fff])\s+(?=[\u3400-\u9fff])', '', line) for line in lines]
                label = f'PDF 第 {number} 页' if document is not None else '图片'
                header = (f'# {label}：Windows OCR 草稿\n\n'
                          '> 自动识别草稿；公式、符号、题号、图表和跨页内容必须对照原图核验。\n\n')
                md.write_text(header + '\n'.join(cleaned) + '\n', encoding='utf-8')
                record = {'key': key, 'status': 'success', 'elapsed_seconds': round(time.monotonic()-started, 2),
                          'source_name': source.name, 'result': response}
                meta.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
                stats['success'] += 1
                print(f'{stem}: OCR draft created', flush=True)
            except Exception as exc:
                record = {'key': key, 'status': 'failed', 'error': str(exc),
                          'elapsed_seconds': round(time.monotonic()-started, 2), 'source_name': source.name}
                meta.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
                stats['failed'] += 1
                print(f'{stem}: FAILED: {exc}', file=sys.stderr, flush=True)
    print(json.dumps(stats, ensure_ascii=False))
    return 1 if stats['failed'] else 0


if __name__ == '__main__':
    sys.exit(main())

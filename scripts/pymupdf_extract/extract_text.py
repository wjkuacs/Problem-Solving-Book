"""Extract existing PDF text layers as unverified Markdown; this is not OCR."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import pymupdf


def pages_from_spec(spec, total):
    pages = set()
    for part in spec.split(','):
        pieces = part.strip().split('-')
        if not 1 <= len(pieces) <= 2 or not all(p.isdigit() for p in pieces):
            raise ValueError(f'Invalid page specification: {part}')
        start = int(pieces[0])
        end = int(pieces[-1])
        if start < 1 or start > end or end > total:
            raise ValueError(f'Page outside 1-{total}: {part}')
        pages.update(range(start, end + 1))
    return sorted(pages)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf', required=True, type=Path)
    parser.add_argument('--pages', required=True)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    source = args.pdf.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256()
    with source.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            digest.update(block)
    fingerprint = digest.hexdigest()
    success = cached = empty = 0
    with pymupdf.open(source) as doc:
        for number in pages_from_spec(args.pages, len(doc)):
            md = output / f'page_{number:04d}.md'
            meta = output / f'page_{number:04d}.json'
            key = {'source_sha256': fingerprint, 'page': number,
                   'engine': 'PyMuPDF.get_text', 'version': pymupdf.VersionBind, 'sort': True}
            if meta.exists():
                old = json.loads(meta.read_text(encoding='utf-8'))
                if old.get('key') != key or not md.is_file():
                    raise RuntimeError(f'Existing output incompatible or incomplete: {meta}; choose a new directory')
                cached += 1
                continue
            if md.exists():
                raise RuntimeError(f'Existing Markdown without metadata: {md}; choose a new directory')
            text = doc[number - 1].get_text('text', sort=True)
            if not text.strip():
                empty += 1
            md.write_text(f'# PDF 第 {number} 页：原有文字层提取\n\n'
                          '> 未校对的原始文字层；公式、题号与段落顺序必须对照原书。此文件不是 OCR 结果。\n\n'
                          + text + '\n', encoding='utf-8')
            meta.write_text(json.dumps({'key': key, 'source_name': source.name,
                                        'characters': len(text), 'empty': not bool(text.strip())},
                                       ensure_ascii=False, indent=2), encoding='utf-8')
            success += 1
    print(json.dumps({'extracted': success, 'cached': cached, 'empty': empty}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())

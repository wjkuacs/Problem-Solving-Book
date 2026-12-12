"""CPU renders at most two pages ahead; the official MCP performs OCR serially."""
import argparse
from collections import deque
from concurrent.futures import ThreadPoolExecutor
import functools
import hashlib
import json
import os
from pathlib import Path
import sys
import time

BASE = Path(__file__).resolve().parent
CACHE = Path(r'D:\Work\Problem-Solving-Book\_work\shuyousheng_scan')
REPO = Path(r'D:\Program Files\Xiaomi-OCR-0')
MODEL = 'longwayxu/xiaomi-ocr-0:bf16'

def configure(port, context):
    sys.dont_write_bytecode = True
    runtime = BASE / 'runtime'
    runtime.mkdir(exist_ok=True)
    os.environ.update(XIAOMI_OCR_REPO=str(REPO), XIAOMI_OCR_BACKEND='ollama',
        XIAOMI_OCR_MODEL=MODEL, XIAOMI_OCR_LOCAL_URL=f'http://127.0.0.1:{port}/v1',
        XIAOMI_OCR_LAYOUT_DEVICE='cpu', XIAOMI_OCR_CONCURRENCY='1',
        PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK='True',
        PADDLE_PDX_CACHE_HOME=str(runtime / 'paddlex_cache'),
        PADDLE_HOME=str(runtime / 'paddle_cache'), HF_HOME=str(runtime / 'hf_cache'),
        MODELSCOPE_CACHE=str(runtime / 'modelscope_cache'),
        MPLCONFIGDIR=str(runtime / 'mpl_cache'), XDG_CACHE_HOME=str(runtime / 'cache'),
        WIN_PD_OVERRIDE_LOCAL_APPDATA=str(runtime), OMP_NUM_THREADS='4', MKL_NUM_THREADS='4')
    layout = CACHE / 'paddlex_cache/official_models/PP-DocLayoutV3'
    if layout.exists():
        os.environ['XIAOMI_OCR_LAYOUT_MODEL_DIR'] = str(layout)
    sys.path[:0] = [str(CACHE / 'python_deps'), str(REPO / 'skills/xiaomi-ocr'), str(REPO)]
    import mcp_ocr_server as ocr
    from pipeline import ollama_backend
    # The installed transport hardcodes 32768; the server env alone cannot override it.
    # Preserve the official prompts, image preparation, decoding and postprocessing.
    original = ollama_backend.complete
    ollama_backend.complete = functools.partial(original, num_ctx=context)
    return ocr

def parse_pages(value, count):
    pages = []
    for part in value.split(','):
        bounds = part.strip().split('-')
        if len(bounds) == 1:
            pages.append(int(bounds[0]))
        elif len(bounds) == 2:
            a, b = map(int, bounds)
            if a > b:
                raise ValueError('Descending page range')
            pages.extend(range(a, b + 1))
        else:
            raise ValueError('Use pages such as 11-13,20')
    if not pages or any(p < 1 or p > count for p in pages):
        raise ValueError(f'Pages must be between 1 and {count}')
    return list(dict.fromkeys(pages))

def atomic_text(path, text):
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(text, encoding='utf-8')
    temp.replace(path)

def run(args):
    if args.num_ctx < args.max_tokens + 512:
        raise ValueError('Context must leave room for image and prompt tokens')
    ocr = configure(args.port, args.num_ctx)
    import pymupdf as fitz
    source = args.pdf.resolve(strict=True)
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    with source.open('rb') as stream:
        fingerprint = hashlib.file_digest(stream, 'sha256').hexdigest()
    with fitz.open(source) as doc:
        pages = parse_pages(args.pages, len(doc))
    settings = dict(model=MODEL, mode=args.mode, dpi=args.dpi, max_tokens=args.max_tokens,
                    num_ctx=args.num_ctx, source_sha256=fingerprint, schema=1)
    key = hashlib.sha256(json.dumps(settings, sort_keys=True).encode()).hexdigest()
    todo = []
    for n in pages:
        md, meta = out / f'page_{n:04}.md', out / f'page_{n:04}.json'
        try:
            cached = json.loads(meta.read_text(encoding='utf-8'))
            if cached.get('cache_key') == key and cached.get('markdown', '').strip() and not md.exists():
                atomic_text(md, cached['markdown'])
            text = md.read_text(encoding='utf-8')
            if cached.get('cache_key') == key and text.strip() and cached.get('markdown') == text:
                print(f'CACHED {n}', flush=True)
                continue
        except (OSError, ValueError):
            pass
        # Existing results from another source/configuration are never silently overwritten.
        if md.exists() or meta.exists():
            raise RuntimeError(f'Output conflict at page {n}; choose a new --output directory')
        todo.append(n)

    def render(n):
        started = time.monotonic()
        image = out / f'page_{n:04}.png'
        # The document belongs only to this single producer thread (PyMuPDF is not thread safe).
        with fitz.open(source) as doc:
            doc[n-1].get_pixmap(dpi=args.dpi, alpha=False).save(image)
        return n, image, round(time.monotonic() - started, 3)

    started = time.monotonic()
    failed = 0
    # Only rendering runs in the producer; no concurrent calls into the MCP layout model.
    with ThreadPoolExecutor(max_workers=1) as producer:
        iterator = iter(todo)
        pending = deque()
        def submit_next():
            n = next(iterator, None)
            if n is not None:
                pending.append((n, producer.submit(render, n)))
        submit_next()
        submit_next()
        while pending:
            n, future = pending.popleft()
            try:
                _, image, render_seconds = future.result()
                submit_next()
                print(f'OCR {n}', flush=True)
                t = time.monotonic()
                result = ocr.ocr_image(image_path=str(image), mode=args.mode,
                                       max_tokens=args.max_tokens, concurrency=1)
                if not result.get('markdown', '').strip():
                    raise RuntimeError('Empty response; page not cached as successful')
                result.update(settings, cache_key=key, pdf_page=n, source=str(source),
                              render_seconds=render_seconds, ocr_seconds=round(time.monotonic()-t, 3))
                # Publish Markdown last; it is the completion marker.
                atomic_text(out / f'page_{n:04}.json', json.dumps(result, ensure_ascii=False, indent=2))
                atomic_text(out / f'page_{n:04}.md', result['markdown'])
                error = out / f'page_{n:04}.error.txt'
                if error.exists():
                    error.unlink()
                print(f'DONE {n}: {len(result["markdown"])} chars, {result["ocr_seconds"]}s', flush=True)
            except Exception as exc:
                # Render failures also advance the bounded producer.
                if future.exception() is not None:
                    submit_next()
                failed += 1
                atomic_text(out / f'page_{n:04}.error.txt', str(exc))
                print(f'FAILED {n}: {str(exc)[:350]}', flush=True)
    print(json.dumps(dict(completed=len(todo)-failed, cached=len(pages)-len(todo), failed=failed,
                          seconds=round(time.monotonic()-started, 3)), ensure_ascii=False), flush=True)
    return 1 if failed else 0

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf', type=Path, required=True)
    parser.add_argument('--pages', required=True, help='1-based PDF pages, e.g. 11-13,20')
    parser.add_argument('--output', type=Path, required=True, help='Use <book>/ocr/<source-name>')
    parser.add_argument('--mode', choices=['region', 'page'], default='region')
    parser.add_argument('--dpi', type=int, default=144)
    parser.add_argument('--num-ctx', type=int, default=8192)
    parser.add_argument('--max-tokens', type=int, default=4096)
    parser.add_argument('--port', type=int, default=11434)
    sys.exit(run(parser.parse_args()))

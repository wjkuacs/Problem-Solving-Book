"""Start the existing Ollama installation with GPU enabled; no model downloads."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import time
import urllib.request

BASE = Path(__file__).resolve().parent
CACHE = Path(r'D:\Work\Problem-Solving-Book\_work\shuyousheng_scan')
MODEL = 'longwayxu/xiaomi-ocr-0:bf16'

def api(path, port=11434):
    with urllib.request.urlopen(f'http://127.0.0.1:{port}{path}', timeout=3) as r:
        return json.load(r)

def verify_gpu(port=11434):
    """Load without generating text, then reject CPU or wrong-context placement."""
    payload = {'model': MODEL, 'stream': False, 'keep_alive': '30m',
               'options': {'num_ctx': 8192}}
    request = urllib.request.Request(f'http://127.0.0.1:{port}/api/generate',
        data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=300) as response:
        result = json.load(response)
    if result.get('error'):
        raise RuntimeError(result['error'])
    loaded = next((m for m in api('/api/ps', port).get('models', []) if m['name'] == MODEL), None)
    if not loaded or not loaded.get('size') or loaded.get('size_vram', 0) < loaded['size'] * 0.95:
        raise RuntimeError('GPU placement check failed; CPU fallback is forbidden. Inspect the service and VRAM, or use a free port.')
    if loaded.get('context_length') != 8192:
        raise RuntimeError('Expected context_length=8192; refusing an unverified runtime.')
    print('PREFLIGHT OK: GPU residency >=95%, context=8192; serial OCR required.', flush=True)
    return loaded

def start(port=11434, backend='vulkan'):
    runtime = BASE / 'runtime'
    runtime.mkdir(exist_ok=True)
    try:
        data = api('/api/tags', port)
    except Exception:
        data = None
    if data is not None:
        if MODEL not in [x['name'] for x in data.get('models', [])]:
            raise RuntimeError('An existing service occupies this port without the OCR model. Choose another port; it was not stopped.')
        verify_gpu(port)
        print('Reusing GPU-verified existing service.', flush=True)
        return
    exe = Path(os.environ.get('LOCALAPPDATA', '')) / 'Programs/Ollama/ollama.exe'
    if not exe.exists():
        exe = Path(r'C:\Users\UserName\AppData\Local\Programs\Ollama\ollama.exe')
    if not (CACHE / 'ollama_models/manifests/registry.ollama.ai/longwayxu/xiaomi-ocr-0/bf16').exists():
        raise RuntimeError('Existing BF16 model cache not found; no download attempted.')
    env = os.environ.copy()
    # -1 in the previous launcher hid the NVIDIA GPU from Ollama.
    for name in ('CUDA_VISIBLE_DEVICES', 'GGML_VK_VISIBLE_DEVICES', 'OLLAMA_LLM_LIBRARY'):
        env.pop(name, None)
    env.update(OLLAMA_HOST=f'127.0.0.1:{port}', OLLAMA_MODELS=str(CACHE / 'ollama_models'),
               OLLAMA_NOPRUNE='true', OLLAMA_VULKAN='false', OLLAMA_NUM_PARALLEL='1',
               OLLAMA_MAX_LOADED_MODELS='1', OLLAMA_CONTEXT_LENGTH='8192',
               OLLAMA_KEEP_ALIVE='30m', LOCALAPPDATA=str(runtime / 'localappdata'),
               OLLAMA_LOGS=str(runtime / 'logs'))
    if backend == 'vulkan':
        env.update(OLLAMA_VULKAN='true', CUDA_VISIBLE_DEVICES='-1')
    (runtime / 'localappdata').mkdir(exist_ok=True)
    (runtime / 'logs').mkdir(exist_ok=True)
    with (runtime / 'ollama.stdout.log').open('ab') as out, (runtime / 'ollama.stderr.log').open('ab') as err:
        proc = subprocess.Popen([str(exe), 'serve'], env=env, stdin=subprocess.DEVNULL,
                                stdout=out, stderr=err, creationflags=subprocess.CREATE_NO_WINDOW)
    (runtime / 'ollama.pid').write_text(str(proc.pid), encoding='utf-8')
    for _ in range(40):
        if proc.poll() is not None:
            raise RuntimeError(f'Ollama exited ({proc.returncode}); see runtime/ollama.stderr.log')
        try:
            data = api('/api/tags', port)
        except (OSError, ValueError):
            time.sleep(0.5)
            continue
        if MODEL not in [x['name'] for x in data.get('models', [])]:
            raise RuntimeError('BF16 model absent from the running service')
        verify_gpu(port)
        print(f'GPU-verified Ollama ready: http://127.0.0.1:{port}; PID {proc.pid}', flush=True)
        return
    raise RuntimeError('Ollama did not become ready; see runtime logs')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=11434)
    parser.add_argument('--backend', choices=['cuda', 'vulkan'], default='vulkan')
    args = parser.parse_args()
    start(args.port, args.backend)

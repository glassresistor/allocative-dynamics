"""GPU probe for the local R³-Bench reimplementation run (docs/39 blocked item 1).

Usage: python3 r3bench_local/check_gpu.py [--json]
Reports torch device availability, VRAM total/free, and a recommended model tier
for a 24 GB RDNA3 card (RX 7900 XTX) or whatever it actually finds. Pure probe —
serves nothing, allocates no model weights.
"""
import json
import sys

# model -> approximate quantized weight size in GB (Q4_K_M class GGUF / AWQ)
TIERS = [
    ('qwen2.5-7b-instruct', 4.6),
    ('qwen2.5-14b-instruct', 8.9),
    ('mistral-small-24b-instruct', 14.3),
    ('qwen2.5-32b-instruct', 19.5),
]
KV_GIB_PER_8K_CTX = 1.5   # rough KV-cache headroom per model at 8k context, Q4 weights


def probe():
    info = dict(torch_available=False, device=None, vram_total_gib=0.0,
                vram_free_gib=0.0, rocm_version=None)
    try:
        import torch
        if torch.cuda.is_available():
            p = torch.cuda.get_device_properties(0)
            info.update(torch_available=True, device=p.name,
                        vram_total_gib=p.total_memory / 2**30,
                        rocm_version=getattr(torch.version, 'hip', None))
            free, total = torch.cuda.mem_get_info()
            info['vram_free_gib'] = free / 2**30
    except Exception as e:
        info['probe_error'] = str(e)[:120]
    return info


def recommend(info):
    budget = max(0.0, info['vram_free_gib']) - 1.0   # leave ~1 GiB for runtime overhead
    fits = [name for name, sz in TIERS if sz + KV_GIB_PER_8K_CTX <= budget]
    return fits[-1] if fits else None


def main():
    info = probe()
    rec = recommend(info)
    print(json.dumps(info, indent=1) if '--json' in sys.argv else '')
    print(f"device: {info['device'] or 'NONE (CPU fallback — expect very slow runs)'}")
    print(f"VRAM total/free GiB: {info['vram_total_gib']:.1f} / {info['vram_free_gib']:.1f}")
    if rec:
        sz = dict(TIERS)[rec]
        print(f"recommended tier: {rec} (~{sz:.1f} GiB Q4 weights + ~{KV_GIB_PER_8K_CTX:.1f} GiB KV @8k ctx)")
        print("serving example (vLLM, ROCm):")
        print(f"  HSA_OVERRIDE_GFX_VERSION=11.0.0 vllm serve {rec} --quantization awq_marlin "
              f"--max-model-len 8192 --gpu-memory-utilization 0.90")
        print("serving example (llama.cpp HIP):")
        print(f"  llama-server -m {rec}-Q4_K_M.gguf -ngl 99 -c 8192 --host 0.0.0.0 --port 8080")
    else:
        print("no tier fits current free VRAM — reduce --max-model-len or use a smaller quant")


if __name__ == '__main__':
    main()

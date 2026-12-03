# Phase 3 · Inference and efficiency (edge track) — Weeks 5–6

- **AIEFS:** Phase 07 L12 (KV cache, FlashAttention), L16 (speculative decoding) · Phase 10 L11 (INT8, GPTQ, AWQ, GGUF), L12 (inference optimization), L15 (EAGLE-3) · Phase 17 L04–L09 (serving internals, vLLM, production quantization), L12 (edge inference: ANE, Hexagon, WebGPU, Jetson) · Phase 04 L15 (real-time edge deployment).
- **Supplement:** MIT 6.5940 lectures on quantization, pruning, distillation, efficient LLM deployment · kipply's *Transformer Inference Arithmetic* · llama.cpp README · ExecuTorch docs.
- **Feeds:** Folio directly, and the quantization work in the CSF thesis.

## Can you answer?
- [ ] How much memory does the KV cache of a 7B model need at 8K context?
- [ ] Why does continuous batching raise throughput?
- [ ] Is decoding memory-bandwidth-bound or compute-bound, and why does that matter on a phone?

# Model Card — Acronous LLM (Runtime Profile v0.1)

> **Read this first:** This release is a **runtime profile + orchestration layer**, not a newly trained foundation model. No base-model weights were trained or fine-tuned by Acronous in v0.1.

## Model details

| Field | Value |
|---|---|
| Name | Acronous LLM Runtime Profile v0.1 |
| Base model (default) | `Qwen/Qwen3.5-2B` via Ollama (`qwen3.5:2b`), Apache 2.0 — verify current license on the base model card before redistribution |
| Other supported bases | Any locally installed Ollama open-weight model passing the registry gates (`qwen3.5:4b`, `gemma3:4b`, `gemma3n:e4b`, `phi4-mini:3.8b`, `qwen2.5vl:7b`, future releases) |
| Modality | Text (default); vision via `qwen2.5vl:7b` when installed |
| Languages | English + Indic (Hindi and code-mixed probes included) |
| Training by Acronous | **None in v0.1.** Dataset distillation produces JSONL instruction pairs; GPU LoRA/DPO is gated on a future stage |
| License (Acronous code) | Apache-2.0 |
| Developer | Hritesh Kumar Patro / Acronous (India) |
| Repository | https://github.com/hriteshkumarpatro-design/Acronous-LLM |

## Intended use

Self-hosted private-VPS assistants, Indic and code-mixed chat, free on-device folder reading/creation (inline read-only analysis with size/count caps; no server-side folder storage), RAG-grounded question answering with abstention, MCP tool serving, and agentic workflows. Designed for CPU-only 24GB / 4-core VPS hosting with zero per-call external model costs.

## How it works

1. `model_registry.py` reads local Ollama `/api/tags`.
2. `model_catalog.json` classifies installed tags (including newly released models via `family_rules`) and filters blocked/slow/weak/unlicensed candidates.
3. At most one candidate per hourly cycle is benchmarked on 6 fixed local probes (`evals/probe_prompts.json`) with `think:false`, `num_ctx=4096`, low temperature, measuring quality, tok/s, TTFT, non-empty rate, refusal rate and `<think>` leakage.
4. A candidate is promoted only if it passes RAM (≤85%), disk (≥40GB free), speed, refusal (≤15%), non-empty (100%), no-think-leak and license gates, **and** beats the champion by ≥0.08 composite score (`0.55·quality + 0.30·speed + 0.15·reliability`).
5. The active map is written atomically to `DATA_DIR/model-registry/active.json` and served at `GET /v1/models/active`.

## Evaluation (local CPU benchmark)

The probe suite is published in [evals/probe_prompts.json](evals/probe_prompts.json) and the registry stores measured scores in `DATA_DIR/model-registry/scores.json`. Reference host measurements from the Acronous Contabo 4-core Ampere CPU VPS (24GB RAM, `num_ctx=4096`, one slot):

| Model | Measured decode | Role |
|---|---|---|
| `qwen3.5:2b` | ~31–34 tok/s | default chat / fast |
| `qwen3.5:4b` | ~15–18 tok/s | code / depth |
| `qwen2.5-coder:7b` | ~2.6 tok/s | legacy code specialist |
| `qwen2.5:3b` | ~5.7 tok/s | legacy fallback |
| `qwen3:8b` | ~2.35 tok/s | blocked (90s timeouts) |
| `qwen2.5:1.5b` | ~10.5 tok/s | blocked (refusals despite system prompt) |

Independent third-party benchmark numbers are intentionally omitted; run `POST /v1/models/refresh` on your own hardware to reproduce scores.

## Limitations

- **No trained weights in v0.1.** Quality is bounded by the chosen open-weight base model.
- **CPU-only hosting trades speed for cost.** Larger models (>4.5B) are blocked on the CPU gate; 8B+ can cause timeouts.
- **`think:false` must be set at the call site** for Qwen3.5 on Ollama's OpenAI-compatible route; the native `/api/chat` route is used in `core/llm.py` for this reason.
- **Retrieval quality depends on corpus quality.** The RAG confidence gate prefers abstention over fabrication when evidence is weak.
- **Benchmark probes are small and deterministic** — they gate CPU safety and basic reliability, not full academic capability. Do not cite them as general LLM benchmarks.
- **Privacy:** do not put personal data in public datasets; DPDP consent and sector data-residency rules apply in India.

## Ethical & safety notes

- The system prompt forbids inventing names, dates, or numbers not present in provided sources and avoids refusal openers while still allowing honest "I don't know" abstention when RAG confidence is low.
- On-device folder creation writes only to the user's own device; inline folder analysis is read-only and in-memory, with file-count/size caps and no VPS folder storage.
- Registry auto-pull is **off by default** (`ACRONOUS_MODEL_AUTO_PULL=false`) to prevent unauthorized downloads or disk exhaustion.

## Attribution

See [NOTICE](NOTICE). Base Qwen models are copyright their respective authors and distributed under their own licenses; Acronous does not claim ownership of base weights.

# Acronous LLM

**Self-hosted, benchmark-driven open-source LLM runtime.** Acronous is a private-VPS-first AI brain that discovers locally installed open-weight Ollama models, benchmarks them on the real host, and automatically promotes the best one — plus RAG, episodic memory, a knowledge graph, MCP, free on-device folder reading/creation, and a local agentic runtime.

> **Honest lineage:** Acronous does **not** currently train foundation-model weights. It orchestrates open-weight base models (default `qwen3.5:2b`, Apache 2.0) with its own system prompt, benchmark-driven model registry, retrieval, memory, and agentic stack. See [MODEL_CARD.md](MODEL_CARD.md) and [NOTICE](NOTICE).

## Highlights

- **Auto-upgrading model layer** — `acronous_llm/model_registry.py` + `model_catalog.json` discover installed Ollama tags, classify new releases via `family_rules`, run fixed CPU benchmarks for text roles (6 probes) and a synthetic-image probe for vision, enforce RAM/disk/speed/license gates, and atomically publish `DATA_DIR/model-registry/active.json`. Pin any role with `ACRONOUS_MODEL_LOCK_CHAT|CODE|FAST|VISION`.
- **CPU-safe vision & dataset analysis** — `core/vision_pipeline.py` downscales to ≤768px, uses the native Ollama `/api/chat` route with `think:false`, auto-benchmarks CPU-safe VLMs (`qwen2.5vl:3b`, multimodal `gemma3:4b`), and applies a medical safety gate (descriptive observations + clinician referral, never a diagnosis). `core/data_analyzer.py` profiles CSV/TSV/JSON deterministically on CPU (types, missing, correlations, outliers) with 5MB/50k-row caps.
- **Verified code solving** — `core/code_runner.py` runs generated Python in a restricted subprocess against test cases and feeds real failures back for repair (`POST /v1/code/solve`, synchronous or async job). External execution feedback is the reliable form of LLM self-correction.
- **Fully self-hosted policy** — all inference goes to your own Ollama; no Workers AI, Gemini, OpenRouter, or metered model APIs. Internet search is data fetching only.
- **Shared brain** — hybrid BM25 + dense RAG behind a confidence gate, extractive "I don't know" fast path, 32-domain autonomous internet learning with a `KnowledgeGraph`, bounded dataset distillation (`self_trainer.py`), and optional GPU LoRA in a later stage.
- **Agentic runtime** — LangGraph-compatible state machine (deterministic fallback), A2A/Crew-style roles, bounded tool registry, MCP JSON-RPC 2.0 server + client, SQLite memory/vectors/traces, inline read-only folder analysis (no public VPS folder storage).
- **CPU-first engineering** — static system prompt for Ollama KV-cache reuse, pinned `num_ctx=4096`, one loaded model, `keep_alive=24h`, 900ms search cap, `think:false` where required, and measured per-model sampling budgets.

## Quick start (zero paid services)

```bash
# 1. Install Ollama and pull a CPU-safe base model
ollama pull qwen3.5:2b

# 2. Build the Acronous Ollama profile
ollama create acronous -f Modelfile
ollama run acronous "In two sentences, explain why the sky is blue."

# 3. Run the brain container (needs Python 3.11, Ollama reachable at http://ollama:11434)
pip install fastapi uvicorn pydantic requests beautifulsoup4 lxml pillow numpy httpx openai
export DATA_DIR=./data
export ACRONOUS_MODEL_AUTO_SELECT=true
uvicorn acronous_llm.server:app --host 127.0.0.1 --port 8000
```

Set `ACRONOUS_INTERNAL_SECRET` before exposing the brain; every route except `/health` and `/v1/wakeup` fails closed without `X-Acronous-Internal-Key`.

## Auto-upgrading models

```bash
# Inspect active model map and discovered candidates
curl -H "X-Acronous-Internal-Key: $ACRONOUS_INTERNAL_SECRET" http://127.0.0.1:8000/v1/models/active
curl -H "X-Acronous-Internal-Key: $ACRONOUS_INTERNAL_SECRET" http://127.0.0.1:8000/v1/models/candidates

# Pull any newly released open model, then trigger a refresh
ollama pull gemma3:4b
curl -X POST -H "X-Acronous-Internal-Key: $ACRONOUS_INTERNAL_SECRET" \
     -H "Content-Type: application/json" -d '{"force":true,"run_benchmark":true}' \
     http://127.0.0.1:8000/v1/models/refresh
```

It promotes the new model **only if** it passes all gates and beats the champion by ≥0.08 composite score. Full docs: [acronous_llm/MODEL_REGISTRY.md](acronous_llm/MODEL_REGISTRY.md).

## Registry & availability

| Platform | Artifact |
|---|---|
| GitHub | `hriteshkumarpatro-design/Acronous-LLM` (source, docs, releases) |
| Ollama user library | **Live:** `ollama run hriteshkumarpatro/acronous` — https://ollama.com/hriteshkumarpatro/acronous |
| Hugging Face | `Acronous` org — [model profile](https://huggingface.co/Acronous/Acronous-LLM-Profile), [dataset](https://huggingface.co/datasets/Acronous/indic-folder-instruct), [demo Space](https://huggingface.co/spaces/Acronous/acronous-runtime-demo) |
| PyPI | [`pip install acronous`](https://pypi.org/project/acronous/) (v0.1.1) |
| npm | [`npm i acronous`](https://www.npmjs.com/package/acronous) (v0.1.1; JS SDK in `sdk/js/`) |
| Python SDK / API | `GET /v1/models/active`, `/v1/chat`, `/v1/mcp` (see [openapi.yaml](openapi.yaml)) |

## Documentation

- [MODEL_CARD.md](MODEL_CARD.md) — lineage, capabilities, limitations, evaluation
- [NOTICE](NOTICE) — base-model attribution and license obligations
- [acronous_llm/MODEL_REGISTRY.md](acronous_llm/MODEL_REGISTRY.md) — registry design & flags
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — private-VPS architecture
- [docs/DPDP-DEPLOYMENT.md](docs/DPDP-DEPLOYMENT.md) — Indian data-protection deployment notes
- [docs/PUBLISHING.md](docs/PUBLISHING.md) — Ollama / Hugging Face / GitHub release runbook

## License

Your code in this repository is Apache-2.0 ([LICENSE](LICENSE)). Base models keep their own licenses ([NOTICE](NOTICE)).

Built in India by **Hritesh Kumar Patro** / Acronous.

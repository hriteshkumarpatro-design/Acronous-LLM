# Acronous — Private-VPS Agentic Architecture

All runtime intelligence, folder storage, MCP, observability, and workflow automation execute **on your private VPS** (reference host: 24GB RAM / 300GB disk, CPU-only). The VPS is **never a public cloud service**: nginx binds loopback only, the brain publishes only on the Docker gateway, and every origin request requires `X-Acronous-Internal-Key` (fail-closed). Public traffic goes exclusively through gateway Workers that inject that secret; confidential folder storage lives only on the VPS. The developer laptop is used only as a deployment/verification tool.

## Brain (`acronous_llm/`)
| Layer | Default (works on CPU) | Optional self-hosted backend |
|---|---|---|
| Schemas | Pydantic `BaseModel` | — |
| Model registry | Benchmark-driven auto-selector (`model_registry.py` + `model_catalog.json`) | local Ollama only |
| Orchestration | LangGraph-compatible state machine (`plan → context → delegate → tools → reflect → respond`) | `langgraph` |
| Multi-agent | Native A2A + Crew-style roles (planner, researcher, analyst, coder, folder_agent, critic) | `crewai`, remote A2A |
| Context | Budgeted static-first context assembler, history compaction, token estimation | — |
| Tools | Bounded validated registry (RAG, memory, web, folder, HTTP, MCP, workflows) | — |
| Memory | Local SQLite episodic/semantic/procedural | Mem0, Letta, Zep |
| Vectors | Local NumPy/SQLite | Qdrant, pgvector, Milvus, Weaviate, Chroma |
| Observability | Local nested-span trace store (latency, tool spans, token spend) | Langfuse, Arize Phoenix, Pydantic Logfire, W&B Weave, LangSmith |
| Workflows | Declarative local runner | n8n, Dify, Flowise, Langflow |
| MCP | Server + outbound client (`/v1/mcp`, JSON-RPC 2.0) | — |

Enable optional services only on larger hardware via `docker compose --profile agentic` (default VPS memory budget is unchanged).

## VPS Folder Workspace (fixed storage)
- Root: `DATA_DIR/folders/<safe_user_key>/<folder_name>/` on the VPS.
- AI both **analyzes** uploaded/VPS folders and **creates real folders + files** on the VPS. Clients browse them and can download a VPS-built zip; no folder runtime runs on user devices.
- Strict quotas: 2GB global, 256MB/user, 50 folders/user, 200 files/folder, 256KB/file, 40GB free-disk floor, LRU pruning, path-traversal protection. Exhaustion → HTTP `507 storage_limit`.
- `user_key` is derived server-side from identity; entitlements sync into `DATA_DIR/agentic/entitlements.db` via `X-Acronous-Sync-Secret`.

## Speed architecture (do not regress)
- `SYSTEM_PROMPT` in `core/llm.py` is **static and byte-identical** so Ollama's prefix KV-cache stays warm. Dynamic context is injected after stable history.
- Pinned `OLLAMA_CTX=4096`, `OLLAMA_NUM_PARALLEL=1`, `OLLAMA_MAX_LOADED_MODELS=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`, `keep_alive=24h`.
- `classifyQuery()` / regex routing skips model calls for greetings and simple intents; web search phase capped at 900ms.
- `think:false` on the native `/api/chat` route for Qwen3.5 (the OpenAI-compatible route ignores it and can return empty content).

## Policy
- **Fully self-hosted:** zero external/rate-limited model services in any request path. Internet search is data fetching, not a model service.
- **Model upgrades:** `model_registry.py` benchmarks newly installed Ollama models locally and promotes only measured winners; `ACRONOUS_MODEL_AUTO_PULL` is off by default.

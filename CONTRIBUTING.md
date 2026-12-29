# Contributing to Acronous LLM

Thanks for contributing. Acronous is a fully self-hosted, zero-metered-model-service runtime.

## Ground rules
- **No external/rate-limited model services** in any request path (no Workers AI, Gemini, OpenRouter). Internet search for data is allowed.
- **Never commit secrets, real VPS IPs, keys, or user data.**
- **CPU-first:** default VPS is 24GB RAM / 4-core CPU; keep models and probes bounded.
- **Honest lineage:** never claim trained weights or fabricated benchmarks.

## Development
```bash
python -m py_compile acronous_llm/model_registry.py acronous_llm/config.py acronous_llm/core/llm.py acronous_llm/server.py
python -c "import json; json.load(open('model_catalog.json'))"
```

## Adding an open-weight candidate
Add an entry to `candidates` in `acronous_llm/model_catalog.json` (name, role, params_b, license, quality prior). Set `auto_pull: true` only for permissively licensed, CPU-safe models. Newly installed Ollama tags are auto-classified by `family_rules` and evaluated by the local benchmark before any promotion.

## Pull requests
1. Fork and branch from `main`.
2. Keep diffs focused; include the measured local benchmark result when changing model routing.
3. Run checks above and describe hardware used.
4. Open a PR with a clear problem/solution summary.

License: Apache-2.0 ([LICENSE](LICENSE)); third-party notices in [NOTICE](NOTICE).

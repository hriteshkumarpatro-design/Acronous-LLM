---
license: apache-2.0
base_model: Qwen/Qwen3.5-2B
pipeline_tag: text-generation
language:
  - en
  - hi
tags:
  - ollama
  - self-hosted
  - indic
  - agentic
  - runtime-profile
  - mcp
---

# Acronous LLM — Runtime Profile v0.1

**Acronous is a self-hosted, benchmark-driven LLM runtime — not trained weights in v0.1.**

This repository publishes the Acronous Ollama profile (`Modelfile`), its
auto-upgrading model registry (`model_catalog.json`), and documentation.
Base weights are `Qwen/Qwen3.5-2B` (Apache 2.0; see the base model card).
Acronous contributes the system prompt, CPU-safe pinned parameters, a local
benchmark-driven model selector, RAG + knowledge graph, and an agentic/MCP
runtime.

- GitHub: https://github.com/hriteshkumarpatro-design/Acronous-LLM
- Ollama: `ollama run hriteshkumarpatro/acronous`
- Dataset: `Acronous/indic-folder-instruct` (coming with the public release)
- Space: `Acronous/acronous-runtime-demo`

## Run locally
```bash
ollama pull qwen3.5:2b
ollama create acronous -f Modelfile
ollama run acronous "In two sentences, explain why the sky is blue."
```

## Model selection
`model_registry.py` discovers installed Ollama tags, benchmarks ≤1 candidate
per hourly cycle on 6 local probes, enforces RAM/disk/speed/refusal/license
gates, and promotes only measured winners. Auto-pull is off by default.

## Limitations
No base-model fine-tuning in v0.1. CPU-only hosting blocks >4.5B models.
`think:false` must be set at the call site for Qwen3.5 compatibility with
Ollama's OpenAI-compatible route. Benchmark probes are hardware-specific
safety gates, not general capability benchmarks.

## Attribution
Copyright of base weights remains with the Qwen authors. Acronous runtime
code is Apache-2.0. See `NOTICE` in the GitHub repository.

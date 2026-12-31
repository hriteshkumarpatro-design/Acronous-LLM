---
license: apache-2.0
language:
  - en
  - hi
task_categories:
  - question-answering
tags:
  - indic
  - code-mixed
  - folder-intelligence
  - self-hosted
  - evaluation
  - acronous
---

# Acronous Indic & Folder Evaluation Probes

Evaluation-first dataset used by the Acronous self-hosted LLM runtime
(`acronous_llm/model_registry.py`). It contains the fixed, reproducible
**CPU benchmark probe set** that gates model promotion on the host.

## Current contents
- `probe_prompts.json` — six fixed prompts covering grounded QA, factual
  recall, honest abstention, Python code generation, context grounding, and
  Hindi/Indic prompting.
- Automatic Parquet conversion — the Hugging Face `parquet-converter` bot
  mirrors the data into the `refs/convert/parquet` branch so the dataset
  viewer can serve it. This is an automatic, no-action-needed conversion.

## What is NOT in this repo (yet)
- No private user conversations, personal data, or scraped private documents.
- No instruction-tuning JSONL is published here at this time. The runtime's
  optional self-training loop (`acronous_llm/core/self_trainer.py`) writes
  bounded, sanitized JSONL locally on the host; any future public snapshot
  will be reviewed for PII and consent before upload.

## Provenance & privacy
- Maintained by the Acronous organization (`hritesh0214`).
- Source prompts are public and authored for this project; no PII.
- DPDP consent and data-residency rules apply to any derivative dataset.

## Intended use
Reproducing the Acronous local CPU model-benchmark and evaluating
groundedness, abstention, code generation, and Indic prompting of small
open-weight models.

## Query the Parquet version

```python
from datasets import load_dataset

ds = load_dataset("Acronous/indic-folder-instruct")
print(ds)
```

Related: https://github.com/hriteshkumarpatro-design/Acronous-LLM

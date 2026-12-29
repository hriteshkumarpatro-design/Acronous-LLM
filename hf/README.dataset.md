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
  - acronous
---

# Acronous Indic & Folder-Instruct Dataset

Instruction pairs distilled by the Acronous self-hosted brain
(`acronous_llm/core/self_trainer.py`) from its bounded, deduplicated fact and
conversation store.

## Contents
- Grounded short-form QA (extraction-first, abstention when unsupported)
- Indic / Hindi and code-mixed queries
- Folder-intelligence and document-grounded tasks
- Evaluation probe prompts from `evals/probe_prompts.json`

## Provenance & privacy
- Produced on a private self-hosted VPS; **no private user conversations or PII are included**.
- Source docs are public web facts (RSS + search), sanitized and capped
  (≤20,000 merged pairs, 14-day retention on the host).
- DPDP consent and data-residency rules apply to any derivative dataset.

## Intended use
Reproducing the Acronous local CPU benchmark, evaluating groundedness and
abstention, and future LoRA/DPO adaptation of open-weight small models.

Related: https://github.com/hriteshkumarpatro-design/Acronous-LLM

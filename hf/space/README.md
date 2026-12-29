---
title: Acronous Runtime Demo
emoji: 🧠
colorFrom: indigo
colorTo: blue
sdk: gradio
sdk_version: 5.0.0
app_file: app.py
pinned: false
license: apache-2.0
models:
  - Qwen/Qwen3.5-2B
tags:
  - self-hosted
  - indic
  - ollama
---

# Acronous Runtime Demo

Free CPU-tier Gradio demo of the Acronous self-hosted runtime.

This Space does **not** host model weights. It forwards prompts to the public
`https://api.acronous.com/v1/chat` endpoint when you enter an Acronous API key
(`ak_...`), and otherwise shows the runtime profile and evaluation probes.

- Ollama: `ollama run hriteshkumarpatro/acronous`
- GitHub: https://github.com/hriteshkumarpatro-design/Acronous-LLM

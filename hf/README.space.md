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
`https://api.acronous.com/v1/chat` endpoint (rate-limited) and displays the
active model map from `GET /v1/models/active`, with an honest note that
Acronous v0.1 is a runtime profile over open-weight base models.

Source: https://github.com/hriteshkumarpatro-design/Acronous-LLM

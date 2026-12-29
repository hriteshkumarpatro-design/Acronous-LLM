"""Acronous Runtime Demo — free CPU Gradio Space.

No model weights are hosted here. With an Acronous API key, the demo calls
the self-hosted public API at https://api.acronous.com/v1/chat (Bearer ak_...).
Without a key it shows the runtime profile, Ollama command and evaluation probes.
"""
import json
import os
import urllib.error
import urllib.request

import gradio as gr

API_BASE = os.getenv("ACRONOUS_API_BASE", "https://api.acronous.com").rstrip("/")
OLLAMA_MODEL = "hriteshkumarpatro/acronous"
GITHUB = "https://github.com/hriteshkumarpatro-design/Acronous-LLM"
PROBES = [
    "In two sentences, explain why the sky looks blue.",
    "What is the capital of France? Answer with the city name only.",
    "Write a Python function that reverses a string. Output only the fenced code block.",
    "Using ONLY these facts: 'The launch is on 14 August. The location is Bhubaneswar.' What date is the launch?",
    "एक वाक्य में बताइए कि सूर्य क्यों चमकता है।",
]


def chat(message: str, api_key: str):
    key = (api_key or "").strip()
    if not key:
        return (
            "**No API key provided.** This Space does not host weights.\n\n"
            f"Run locally: `ollama run {OLLAMA_MODEL}`\n\n"
            f"Or enter an Acronous API key (`ak_...`) above to call `{API_BASE}/v1/chat`.\n\n"
            f"Source: {GITHUB}"
        )
    if not key.startswith("ak_"):
        return "API keys start with `ak_`. Create one at https://acronous.com."
    try:
        body = json.dumps({"message": message}).encode("utf-8")
        req = urllib.request.Request(
            f"{API_BASE}/v1/chat",
            data=body,
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data.get("response") or data.get("answer") or str(data)
    except urllib.error.HTTPError as exc:
        return f"API returned HTTP {exc.code}. Check your API key and credits."
    except Exception as exc:
        return f"Could not reach the private brain API: {exc}"


with gr.Blocks(title="Acronous Runtime Demo") as demo:
    gr.Markdown(
        "# Acronous Runtime Demo\n"
        "**Self-hosted, benchmark-driven open-source LLM runtime** — not trained weights in v0.1.\n"
        f"Base model: `Qwen/Qwen3.5-2B` (Apache 2.0) · Ollama: `ollama run {OLLAMA_MODEL}` · "
        f"GitHub: {GITHUB}"
    )
    with gr.Row():
        api_key = gr.Textbox(label="Acronous API key (ak_…, optional)", type="password")
    prompt = gr.Textbox(label="Message", value=PROBES[0], lines=3)
    run = gr.Button("Send")
    output = gr.Markdown()
    run.click(chat, inputs=[prompt, api_key], outputs=output)
    gr.Examples(examples=PROBES, inputs=prompt)
    gr.Markdown(
        "Inference runs on the private self-hosted VPS via `api.acronous.com`; "
        "this Space is a free CPU front end only."
    )

if __name__ == "__main__":
    demo.launch()

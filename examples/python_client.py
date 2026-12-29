"""Minimal Acronous brain client (private internal key + active model lookup).

Usage:
    export ACRONOUS_BRAIN_URL=http://127.0.0.1:8000
    export ACRONOUS_INTERNAL_SECRET=...
    python examples/python_client.py "What is the capital of France?"
"""
import os
import json
import urllib.request
import sys


def _get(path: str):
    base = os.getenv("ACRONOUS_BRAIN_URL", "http://127.0.0.1:8000").rstrip("/")
    key = os.getenv("ACRONOUS_INTERNAL_SECRET", "")
    req = urllib.request.Request(base + path, headers={"X-Acronous-Internal-Key": key})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _post(path: str, payload: dict):
    base = os.getenv("ACRONOUS_BRAIN_URL", "http://127.0.0.1:8000").rstrip("/")
    key = os.getenv("ACRONOUS_INTERNAL_SECRET", "")
    req = urllib.request.Request(
        base + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "X-Acronous-Internal-Key": key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    active = _get("/v1/models/active")
    print("Active models:", active["models"], file=sys.stderr)
    message = " ".join(sys.argv[1:]) or "In two sentences, explain why the sky looks blue."
    try:
        answer = _post("/v1/chat", {"message": message})
    except Exception as exc:
        # Minimal standalone fallback via Ollama when the brain is not running.
        import subprocess
        model = active["models"]["chat"]
        answer = subprocess.check_output(
            ["ollama", "run", model, message], text=True
        ).strip()
        print("[ollama fallback:", exc, "]", file=sys.stderr)
    print(answer.get("response", answer) if isinstance(answer, dict) else answer)

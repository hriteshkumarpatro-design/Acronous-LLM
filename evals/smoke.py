"""Offline CPU smoke test for vision pipeline, data analyzer and code runner."""
import json
import sys
import types
from pathlib import Path

# Avoid importing torch via acronous_llm/__init__.py when running outside Docker.
_root = Path(__file__).resolve().parent.parent
for name, path in (("acronous_llm", _root / "acronous_llm"),
                   ("acronous_llm.core", _root / "acronous_llm" / "core")):
    if name not in sys.modules:
        mod = types.ModuleType(name)
        mod.__path__ = [str(path)]
        sys.modules[name] = mod

from PIL import Image

from acronous_llm.core.code_runner import verify_solution
from acronous_llm.core.data_analyzer import analyze_text
from acronous_llm.core.vision_pipeline import DISCLAIMER, downscale_image, is_medical_context

c = json.load(open("acronous_llm/model_catalog.json", encoding="utf-8"))
assert len(c["candidates"]) >= 8
assert c["policy"]["vision_max_params_b"] == 4.5
assert c.get("vision_probe")
print("catalog OK:", len(c["candidates"]), "candidates")

r = analyze_text("a,b\n1,10\n2,20\n3,30\n4,40\n", "csv", "test")
assert r["ok"] and r["rows"] == 4
assert r["correlations"].get("a ~ b") == 1.0
print("data OK:", r["rows"], "rows, corr=", r["correlations"])

code = "```python\ndef add(a, b):\n    return a + b\n```"
v = verify_solution(code, "assert add(2, 3) == 5\nassert add(-1, 1) == 0")
assert v["ok"], v
bad = verify_solution("```python\ndef add(a, b):\n    return a - b\n```", "assert add(2, 3) == 5")
assert not bad["ok"] and "AssertionError" in bad["output"]
print("code OK: pass + fail feedback captured")

img = downscale_image(Image.new("RGB", (2000, 1000), "red"))
assert img.size == (768, 384)
assert is_medical_context("Is this lesion cancerous?")
assert DISCLAIMER
print("vision OK:", img.size, "medical gate active")

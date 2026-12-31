# Publishing & Registration Runbook

Accounts for the Acronous release:
- GitHub: `https://github.com/hriteshkumarpatro-design/Acronous-LLM`
- Ollama username: `hriteshkumarpatro`
- Hugging Face profile: `https://huggingface.co/hritesh0214` (organization: `Acronous`)

## 1. GitHub
```powershell
git clone https://github.com/hriteshkumarpatro-design/Acronous-LLM.git
# copy scrubbed release files, then:
git add . && git commit -m "feat: Acronous LLM runtime v0.1"
git push -u origin main
git tag v0.1.0; git push origin v0.1.0
```
Add topics `llm`, `ollama`, `self-hosted`, `indic-ai`, `agentic-ai`, `rag`, enable Issues/Discussions, and publish a `v0.1.0` Release.

## 2. Ollama user library (free, no approval required)
1. Sign up / sign in at https://ollama.com/signup with username `hriteshkumarpatro`.
2. Run `ollama signin` or read the generated public key:
   - Windows: `C:\Users\<you>\.ollama\id_ed25519.pub`
   - Linux: `~/.ollama/id_ed25519.pub` or `/usr/share/ollama/.ollama/id_ed25519.pub`
3. Add that public key at https://ollama.com/settings/keys (**Add Ollama Public Key**).
4. Build and test locally:
   ```powershell
   ollama create hriteshkumarpatro/acronous:v0.1 -f Modelfile
   ollama run hriteshkumarpatro/acronous:v0.1 "In two sentences, explain why the sky is blue."
   ```
5. Publish:
   ```powershell
   ollama cp hriteshkumarpatro/acronous:v0.1 hriteshkumarpatro/acronous:latest
   ollama push hriteshkumarpatro/acronous:v0.1
   ollama push hriteshkumarpatro/acronous:latest
   ```
6. Verify: `ollama pull hriteshkumarpatro/acronous` on a clean install; page appears at `https://ollama.com/hriteshkumarpatro/acronous`.

**Note:** un-namespaced `ollama.com/library/acronous` is curated by Ollama maintainers and requires a separate request/PR once there is a track record or trained weights. Everything in the Modelfile (`SYSTEM`, `LICENSE`) is public — no secrets.

## 3. Hugging Face (free)
1. Log in at https://huggingface.co as `hritesh0214`; use the existing `Acronous` organization namespace where applicable.
2. **Dataset** — **live:** `Acronous/indic-folder-instruct` currently publishes the fixed evaluation probe set (`probe_prompts.json`) plus the README card, with an automatically maintained Parquet mirror in `refs/convert/parquet` (the parquet-converter bot's email is informational — no action needed). Do **not** upload private conversations; any future instruction-pair snapshot must be sanitized for PII/consent first. Card YAML: `license: apache-2.0`, `language: [en, hi]`, `task_categories: [question-answering]`, plus provenance.
3. **Space** — **live:** `Acronous/acronous-runtime-demo` is a static documentation Space (no model hosting, no GPU). Upload `hf/space/README.static.md` as `README.md` and `hf/space/index.html`.
4. **Model** → New Model `Acronous/Acronous-LLM-Profile`: upload `Modelfile`, `model_catalog.json`, `README.md` (copy `hf/README.model.md`), `NOTICE`. YAML: `license: apache-2.0`, `base_model: Qwen/Qwen3.5-2B`, `pipeline_tag: text-generation`, `tags: [ollama, self-hosted, indic, agentic, runtime-profile]`. State clearly that no weights were trained by Acronous in v0.1.
   - Your existing `hritesh0214/acronous-a1` has no model card; consider adding a proper card to it or pointing it to the new profile repo so there is no confusion.
5. Upload with a write token (`pip install -U "huggingface_hub[cli]"`, then `hf auth login` or set `HF_TOKEN`):
   ```powershell
   hf upload Acronous/Acronous-LLM-Profile .\Modelfile Modelfile
   hf upload Acronous/indic-folder-instruct .\hf\README.dataset.md README.md
   ```
   Model profile repo also carries `README.md` (from `hf/README.model.md`), `MODEL_CARD.md`, `NOTICE`, `model_catalog.json`, `code_runner.py`, `data_analyzer.py`, and `vision_pipeline.py`.

## 4. Other registrations (completed / prepared)
- **PyPI — live:** `acronous==0.1.1` at https://pypi.org/project/acronous/0.1.1/ (`python -m build && python -m twine upload dist/*`).
- **npm — live:** `acronous==0.1.1` (JS SDK in `sdk/js/`) at https://www.npmjs.com/package/acronous. Future releases: `npm stage publish . --access public`, wait for status `staged`, then a maintainer approves with 2FA proof-of-presence: `npm stage approve <stage-id> --otp <code>` or at https://www.npmjs.com/settings/hriteshk/staged-packages. A plain automation token cannot approve (the registry returns E404 by design). If an older staged version is approved last, run `npm dist-tag add acronous@<version> latest`.
- **Ollama Community Integrations — PR opened:** https://github.com/ollama/ollama/pull/21045
- **IndiaAI / AIKosh / BHASHINI:** ready-to-paste submission dossier in [INDIA-APPLICATIONS.md](INDIA-APPLICATIONS.md) (requires your OTP + entity documents).

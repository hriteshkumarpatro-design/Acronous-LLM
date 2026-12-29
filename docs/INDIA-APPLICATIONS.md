# IndiaAI / AIKosh Contribution Dossier (ready to submit)

These submissions require **your interactive login, OTP (MeriPehchaan), and entity documents
(GST / PAN / CIN / UDYAM / TAN)**, so they cannot be completed from an agent session.
Everything you need to paste is prepared below.

## 1. AIKosh — Organisation onboarding & artefact contribution

- Portal: https://aikosh.indiaai.gov.in/account/register/step-1
- Rolling EOI: https://indiaai.gov.in/article/now-open-expression-of-interest-eoi-to-contribute-datasets-and-ai-artefacts-to-aikosh
- Support: `support@indiaai.gov.in`
- **Eligibility:** organisations only (startups/companies, academic/research, non-profits). Individual submissions are not eligible under the EOI.
- **Flow:** register as Explorer (phone/username/government ID + OTP) → raise request to create an organisation (name, type, website, logo, address + GST/PAN/CIN/UDYAM/TAN) → once approved, SPOC adds you as **Contributor** → upload non-personal, anonymised, India-relevant datasets/models/use cases with complete metadata + licence → organisation admin + platform admin verification → publication.
- Supported dataset formats include CSV, TSV, Parquet, XLSX, JSON, XML, YAML, TXT, MD, audio, video, images. Dataset name must be ≥6 characters with no special characters.

### Ready-to-paste contribution metadata

**Artefact name:** `Acronous Indic & Folder-Instruct Evaluation Probes`
**Type:** Dataset (initial release) — additional anonymised distilled instruction pairs to follow
**Licence:** Apache-2.0
**Source files:** `evals/probe_prompts.json` (also published at https://huggingface.co/datasets/Acronous/indic-folder-instruct)

**Description:**
> A manually authored, non-personal evaluation probe suite from the Acronous self-hosted LLM runtime, covering grounded short-form QA, numerical/temporal grounding, abstention when evidence is absent, code generation, and Hindi/Indic language prompts. Used by the Acronous model registry to benchmark locally installed open-weight Ollama models on CPU-only infrastructure before promotion. Contains no personal data, user conversations, or PII; compliant with DPDP non-personal data requirements.

**Intended use:** Evaluating groundedness, abstention, Indic capability, and CPU-safe latency of small open-weight models for Indian self-hosted deployments.

**Related model / runtime (add under Models / Use Cases in the EOI addendum):**
> Acronous LLM Runtime Profile v0.1 — self-hosted, benchmark-driven open-source LLM runtime with an auto-upgrading Ollama model registry, hybrid BM25+dense RAG behind a confidence gate, episodic memory, MCP JSON-RPC 2.0, and inline read-only folder analysis (no public VPS folder storage). Base model Qwen3.5-2B (Apache 2.0); no base weights trained by Acronous in v0.1.
> GitHub: https://github.com/hriteshkumarpatro-design/Acronous-LLM
> Ollama: https://ollama.com/hriteshkumarpatro/acronous
> Hugging Face: https://huggingface.co/Acronous/Acronous-LLM-Profile

## 2. IndiaAI Compute Portal (future GPU stage)

- Portal: https://compute.indiaai.gov.in/
- Subsidised GPU access (~₹65/GPU-hour average, 40% subsidy cap; 45,000+ GPUs onboarded as of mid-2026).
- Apply when you reach the GPU stage (LoRA/DPO on the distilled dataset → publish `acronous-3b` adapter with evals).
- **Required before applying:** registered entity/D-UPIAN, project plan with exact GPU hours, and an eval plan showing improvement over the base Qwen model.

## 3. BHASHINI ecosystem (optional, language layer)

- Portal: https://bhashini.gov.in/
- Acronous's Indic/Hindi probes and code-mixed voice stack align with BHASHINI's multilingual DPI.
- Register your organisation and propose an integration once the Indic dataset contribution is accepted on AIKosh.

## Checklist before opening the portals
- [ ] Entity registration document (GST / PAN / CIN / UDYAM / TAN)
- [ ] Phone / government ID for MeriPehchaan OTP
- [ ] Organisation logo + website (`https://acronous.com`)
- [ ] Organisation admin / SPOC designation
- [ ] Upload `evals/probe_prompts.json` + licence (`LICENSE`) + this description

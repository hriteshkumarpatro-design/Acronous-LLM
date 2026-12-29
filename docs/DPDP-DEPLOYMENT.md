# DPDP-Aware Deployment Notes (India)

India's Digital Personal Data Protection Act, 2023 and DPDP Rules, 2025 phase in core processing duties by **13 May 2027** (consent notices, security safeguards, 72-hour breach reporting, erasure workflows, penalties up to ₹250 crore). Sector rules can be stricter:

| Data | Rule |
|---|---|
| Payment system data | RBI: store only in India |
| SEBI-regulated cloud data | SEBI: store and process in India |
| Policy/claim records of insurers | IRDAI: India data centres only |
| ICT / financial transaction logs | CERT-In: 180-day logs within Indian jurisdiction |
| Other personal data | DPDP s.16 permits transfer unless the government notifies a restricted country; Sector rules override |

## Practical AI deployment decisions
1. **Keep inference next to the data.** Running the Acronous brain on your own VPS/in-India infrastructure keeps prompts, documents, vector indexes and traces inside your perimeter and reduces processor agreements and audit scope.
2. **Treat logs and recordings as personal data.** Prompt logs, call recordings and transcripts are often kept indefinitely "for quality" and can contain more personal data than the source. Define retention and deletion before launch.
3. **Permission-aware retrieval + audit trails.** An assistant that can search every document needs the same RBAC model as the documents, plus answer-level audit trails.
4. **Document abstention and escalation.** Explain when the system says "I don't know" (RAG confidence gate), how users correct it, and what happens during an outage. Published boundaries build more trust than accuracy claims.
5. **Consent before training.** Do not include private user conversations in public Hugging Face datasets. Sanitize `self_trainer.py` output and keep an explicit lawful basis / consent record.

This document is engineering guidance, not legal advice. Consult a qualified data-protection counsel for your deployment.

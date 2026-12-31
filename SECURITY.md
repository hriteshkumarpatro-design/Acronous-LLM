# Security Policy

## Supported versions
`v0.1.x` — self-hosted runtime profile and model registry.

## Private-brain model
The Acronous brain is designed as a **private internal service**:
- All brain routes except `/health` and `/v1/wakeup` require `X-Acronous-Internal-Key` matching `ACRONOUS_INTERNAL_SECRET` (fail-closed when unset).
- Only trusted gateway Workers should reach the brain; bind the brain to a private Docker gateway or loopback, never a public IP.
- There is **no server-side folder storage**. Folder reading/creation happens on the user's own device; inline folder analysis is read-only and in-memory, bounded by file-count and size caps.
- `ACRONOUS_MODEL_AUTO_PULL` is **off by default** to prevent unapproved downloads.

## Reporting a vulnerability
Please report privately via GitHub Security Advisories on this repository (do not open a public issue with exploit details). Include reproduction steps, affected version, and impact. We will acknowledge within 72 hours.

## Never commit
Real VPS IPs/hostnames, SSH keys, Ollama `id_ed25519` private keys, Razorpay secrets, JWT signing secrets, API keys, or user conversation logs.

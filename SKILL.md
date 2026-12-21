---
name: ai-image-generation-api-directory
description: Curated directory, health-probe scanner, and CLI for AI image generation APIs across free, freemium, pay-per-use, router/aggregator, and local self-hosted diffusion endpoints.
---

# ai-image-generation-api-directory

Use this skill to list, filter by pricing tier, export (JSON/CSV/HTML/YAML), probe endpoint health, and regenerate the curated directory of AI image generation APIs (`ai-image-dir` / `python3 main.py`).

## Guarantees and Scope

- Structured provider registry (`providers.py`): catalogs 7 tiers (`Tier.free`, `Tier.generous_free`, `Tier.free_credits`, `Tier.freemium`, `Tier.payg`, `Tier.router`, `Tier.local`) with OpenAI `/v1/images/generations` compatibility flags, auth styles, model lists, resolution limits, and capabilities.
- Offline catalog inspection & report regeneration (`report_generator.py` / `python3 main.py list|export|report`): runs offline without API keys; live network calls occur only when `scan` or `generate` is explicitly invoked.

## Deterministic CLI Workflow

```bash
# 1. List providers across all 7 tiers or filter free / router tiers
python3 main.py list
python3 main.py list --tier free --format json

# 2. Export provider catalog to JSON, CSV, or HTML
python3 main.py export --format json --output /tmp/image_providers.json
python3 main.py export --format csv --output /tmp/image_providers.csv

# 3. Regenerate README.md deterministically from providers.py and run offline tests
python3 main.py report
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Calibration

When tracking endpoint availability, latency stability, and generated-asset provenance inside an **Analog `0-100` Org Brain** (`org-brain-generator`), represent provider health and asset grounding on continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, Freshness, and Contention scales calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), keeping sub-`70%` degraded or rate-limited provider observations retained in the manifold with their exact `0-100` score.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Attribution and prior-art notice: [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)
- License terms: [LICENSE](LICENSE)

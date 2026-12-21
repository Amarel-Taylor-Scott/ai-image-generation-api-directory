# Attribution, Prior Art, and Originality Notice

This repository contains **original, clean-room Python source code and curated endpoint metadata** released under the MIT License ([LICENSE](LICENSE)). No third-party model weights, proprietary SDKs, or external source files are copied or vendored into this repository; each catalogued API provider or self-hosted project remains governed by its own upstream license and terms of service.

| Concept / Standard Used | Foundational Author(s) / Body | Reference | Our Implementation |
| --- | --- | --- | --- |
| REST Image-Generation Wire Schema | OpenAI `/v1/images/generations` & OpenAPI 3.x REST conventions | Public JSON request/response (`prompt`, `size`, `b64_json` / `url`) interoperability convention | `openai_compatible` classification and cascade client in `providers.py` and `main.py`. |
| HTTP Authentication & Rate-Limit Semantics | IETF HTTP Working Group | RFC 9110 (HTTP Semantics) & RFC 6750 (`Bearer` token usage) | Typed `auth_style` (`bearer`, `x-api-key`, `api-key`, `none`) and status classification in `scanner.py`. |
| Tabular Catalog Serialization | Y. Shafranovich | IETF RFC 4180 (CSV Format) | Multi-format JSON, RFC 4180 CSV, HTML, and YAML catalog export in `main.py` (`cmd_export`). |

Please report any endpoint metadata correction or attribution request via the repository issue tracker.

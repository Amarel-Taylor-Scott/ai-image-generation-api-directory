"""Offline registry and report-generation unit tests (zero network calls)."""

from __future__ import annotations

import tempfile
from pathlib import Path

import providers
import report_generator


def test_providers_registry_nonempty() -> None:
    all_providers = providers.get_providers()
    assert len(all_providers) >= 20


def test_unique_provider_names() -> None:
    names = [p.name for p in providers.PROVIDERS]
    assert len(names) == len(set(names)), "duplicate provider names"


def test_every_provider_has_endpoint_and_tier() -> None:
    for p in providers.PROVIDERS:
        assert p.name.strip()
        assert isinstance(p.tier, providers.Tier)
        assert p.endpoint.strip() or p.signup_url.strip()


def test_get_provider_lookup_case_insensitive() -> None:
    first = providers.PROVIDERS[0]
    found = providers.get_provider(first.name.lower())
    assert found is not None and found.name == first.name


def test_tier_filtering() -> None:
    free = providers.get_providers(tier=providers.Tier.free)
    assert free and all(p.tier == providers.Tier.free for p in free)


def test_report_generator_emits_zero_em_dashes() -> None:
    with tempfile.TemporaryDirectory() as td:
        out_md = Path(td) / "README.md"
        text = report_generator.generate_report(output_file=str(out_md))
        assert out_md.is_file()
        assert "# 🎨 AI Image Generation API Directory" in text
        assert "## Multi-Silo Analog 0-100 Org Brain Pipeline & Ecosystem" in text
        assert "\u2014" not in text

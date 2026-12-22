"""Atualização para o Underkeep 1.0.8 (Fase 2G): entradas do evento de Natal no catálogo versionado.

Só lê o catálogo do repositório (nenhum arquivo do jogo). A validação contra a instalação real fica em
``test_update_from_beta3.test_versioned_catalog_validates_against_the_real_install``.
"""
from __future__ import annotations

import re
from pathlib import Path

from ukloc import l10n

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "ia:fase-2g"
EXPECTED_NEW = {"common": 2, "game": 12, "items": 38, "skills": 4}
TOKEN = re.compile(r"\{[^{}]*\}|%\d|\\n")


def _catalogs() -> dict[str, l10n.Catalog]:
    return l10n.load_catalogs(ROOT / "l10n" / "pt-BR")


def test_new_entries_are_ai_translations_pending_review() -> None:
    catalogs = _catalogs()
    counts = {c: sum(e.origin == ORIGIN for e in cat.entries.values()) for c, cat in catalogs.items()}
    assert counts == EXPECTED_NEW
    for cat in catalogs.values():
        for entry in cat.entries.values():
            if entry.origin == ORIGIN:
                assert (entry.translation_status, entry.review_status) == ("translated", "pending")
                assert entry.text.strip() and "Revisão humana pendente" in entry.review_note


def test_only_parody_names_keep_the_original_text() -> None:
    kept = {(c, i) for c, cat in _catalogs().items() for i, e in cat.entries.items()
            if e.origin == ORIGIN and any(x["code"] == "UNTRANSLATED" for x in e.exceptions)}
    assert kept == {("skills", "item_skill_xmas_snowball"), ("items", "item_xmas_crossbow")}


def test_christmas_entries_keep_the_expected_tokens() -> None:
    """Tokens de formatação dos textos com placeholders (conferidos contra o en da build 27473172)."""
    expected = {
        ("items", "item_xmas_eggnog_feat"): ["{a:left}", "{a:right}", "{heal_amount}", "\\n", "{a:left}",
                                             "{a:right}", "{stamina_amount}"],
        ("items", "item_xmas_snow_globe_feat"): ["{color:push}", "{color_value}", "{color:pop}"],
        ("skills", "item_skill_xmas_snowball_stat_1"): ["{color_ice}", "{a:right}", "{skill_damage}"],
        ("skills", "item_skill_xmas_snowball_stat_2"): ["{a:right}", "{skill_status_chance}"],
        ("game", "grgla_xmas_carp_choice"): ["{color_special}"],
        ("game", "grgla_xmas_carp_02"): ["{color_price}"],
    }
    catalogs = _catalogs()
    for (category, entry_id), tokens in expected.items():
        assert TOKEN.findall(catalogs[category].entries[entry_id].text) == tokens, entry_id


def test_fixed_source_defect_keeps_the_translation() -> None:
    entry = _catalogs()["game"].entries["enter_red_mausoleum_intro_01"]
    assert "[[" not in entry.text and entry.text.count("A escada desce") == 1
    assert "Fase 2G" in entry.context

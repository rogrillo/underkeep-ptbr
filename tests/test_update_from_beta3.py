"""Atualização para o Underkeep 1.0.7 (Fase 2F): lacunas na referência, exceções obsoletas e migração da Beta 3.

Situações reproduzidas com dados sintéticos, a partir do que foi observado na build 27294428:

* um ID continua no slot ``es`` e no script do jogo, mas sumiu do ``en`` porque a entrada anterior perdeu o
  fechamento e o engoliu (``MISSING_IN_REFERENCE``);
* IDs que a Beta 3 acrescentava ao slot (``MISSING_IN_SLOT``) passaram a existir no ``es`` original;
* um jogador com a Beta 3 instalada recebe a atualização e executa o instalador da Beta 4.

Nada do jogo real nem da pasta Documentos real é usado, exceto no último teste, que só LÊ a instalação
real (quando existe e está na build suportada) para validar o catálogo versionado.
"""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys

import pytest

from conftest import REAL_GAME
from ukloc import installer, l10n, shadow, steam
from ukloc.textdb import TextTable, build_text_table_bytes, load_text_table, text_file_name

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import compare_builds  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
GAP = {"code": "MISSING_IN_REFERENCE", "justification": "ID engolido pela entrada anterior no en; segue no es"}
ADD = {"code": "MISSING_IN_SLOT", "justification": "entrada nova só no en; acrescentar ao slot"}
BETA3, BETA4 = "underkeep-ptbr-0.1.0-beta.3", "underkeep-ptbr-0.1.0-beta.4"


def never_running() -> bool:
    return False


def always_running() -> bool:
    return True


def _entry(text: str, source: str, *exceptions: dict[str, str]) -> l10n.Entry:
    return l10n.Entry(source_sha256=source, text=text, translation_status="translated", origin="teste",
                      exceptions=[dict(x) for x in exceptions])


def _codes(report: l10n.CatalogReport) -> set[tuple[str, str, str]]:
    return {(i.code, i.id, i.severity) for i in report.issues}


# ------------------------------------------------------------------ validação de lacunas na referência
def test_reference_gap_is_validated_against_the_slot() -> None:
    catalog = l10n.Catalog("game", entries={"talk_03": _entry("Fala 3 {color_text}", shadow.ABSENT_SHA256, GAP)})
    report = l10n.validate_l10n(catalog, {"talk_02": "Two"}, {"talk_03": "Tres {color_text}"})
    assert report.ok
    assert _codes(report) == {("REFERENCE_GAP", "talk_03", "warning")}
    # Tokens comparados com o slot: tag faltando continua sendo erro.
    bad = l10n.Catalog("game", entries={"talk_03": _entry("Fala 3", shadow.ABSENT_SHA256, GAP)})
    assert ("MARKUP_MISMATCH", "talk_03", "error") in _codes(
        l10n.validate_l10n(bad, {}, {"talk_03": "Tres {color_text}"}))


def test_id_missing_in_reference_without_exception_is_still_an_error() -> None:
    catalog = l10n.Catalog("game", entries={"talk_03": _entry("Fala 3", shadow.ABSENT_SHA256)})
    report = l10n.validate_l10n(catalog, {}, {"talk_03": "Tres"})
    assert ("UNKNOWN_ID", "talk_03", "error") in _codes(report)


@pytest.mark.parametrize("slot, exceptions", [({}, (GAP,)), ({"talk_03": "Tres"}, (GAP, ADD))])
def test_reference_gap_must_replace_an_existing_slot_id(slot: dict[str, str],
                                                        exceptions: tuple[dict[str, str], ...]) -> None:
    catalog = l10n.Catalog("game", entries={"talk_03": _entry("Fala 3", shadow.ABSENT_SHA256, *exceptions)})
    report = l10n.validate_l10n(catalog, {}, slot)
    assert ("REFERENCE_GAP_INVALID", "talk_03", "error") in _codes(report)


def test_reference_gap_requires_the_absence_hash() -> None:
    catalog = l10n.Catalog("game", entries={"talk_03": _entry("Fala 3", l10n.text_sha256("Three"), GAP)})
    assert ("STALE_SOURCE", "talk_03", "error") in _codes(l10n.validate_l10n(catalog, {}, {"talk_03": "Tres"}))


def test_gap_becomes_stale_when_the_id_returns_to_the_reference() -> None:
    catalog = l10n.Catalog("game", entries={"talk_03": _entry("Fala 3", shadow.ABSENT_SHA256, GAP)})
    report = l10n.validate_l10n(catalog, {"talk_03": "Three"}, {"talk_03": "Tres"})
    assert {("REFERENCE_GAP_OBSOLETE", "talk_03", "warning"), ("STALE_SOURCE", "talk_03", "error")} <= _codes(report)
    assert l10n.stale_entries(catalog, {"talk_03": "Three"}) == ["talk_03"]
    assert l10n.stale_entries(catalog, {}) == []


def test_obsolete_slot_addition_becomes_a_plain_replacement() -> None:
    ref = {"page_7": "Page 7"}
    catalog = l10n.Catalog("common", entries={"page_7": _entry("Página 7", l10n.text_sha256("Page 7"), ADD)})
    report = l10n.validate_l10n(catalog, ref, {"page_7": "Página 7 es"})
    assert report.ok and ("SLOT_ADDITION_OBSOLETE", "page_7", "warning") in _codes(report)
    project = l10n.Project("pt-BR", "en", "es", "base", None, "0" * 64, {})
    selection = l10n.select_changes(project, {"common": catalog}, {"common": ref},
                                    {"common": {"page_7": "Página 7 es"}}, "translated")
    assert [(c.id, c.add, c.source_text_sha256) for c in selection.changes] == [
        ("page_7", False, l10n.text_sha256("Página 7 es"))]


def test_select_changes_applies_a_gap_as_replacement_and_refuses_other_unknown_ids() -> None:
    project = l10n.Project("pt-BR", "en", "es", "base", None, "0" * 64, {})
    slot = {"game": {"talk_02": "Dos", "talk_03": "Tres"}}
    ref = {"game": {"talk_02": "Two\r\ntalk_03 = [[Three"}}
    gap = l10n.Catalog("game", entries={"talk_03": _entry("Fala 3", shadow.ABSENT_SHA256, GAP)})
    selection = l10n.select_changes(project, {"game": gap}, ref, slot, "translated")
    assert [(c.id, c.add, c.source_text_sha256) for c in selection.changes] == [
        ("talk_03", False, l10n.text_sha256("Tres"))]
    plain = l10n.Catalog("game", entries={"talk_03": _entry("Fala 3", shadow.ABSENT_SHA256)})
    with pytest.raises(shadow.ShadowError, match="mudou"):
        l10n.select_changes(project, {"game": plain}, ref, slot, "translated")


def test_compare_builds_counts_reference_gaps_apart_from_orphans() -> None:
    old = compare_builds.Extract("1", 1, ["a", "b"], {"a": "A", "b": "B"})
    new = compare_builds.Extract("2", 1, ["a"], {"a": "A"})
    catalog = {"entries": {"a": {"source_sha256": compare_builds.text_sha256("A")},
                           "b": {"source_sha256": shadow.ABSENT_SHA256, "exceptions": [GAP]},
                           "c": {"source_sha256": "0" * 64}}}
    state = compare_builds.catalog_state("game", catalog, old, new)
    assert state.reference_gap == ["b"] and state.orphaned == ["c"] and state.preserved == ["a"]


# ------------------------------------------------------------------ migração Beta 3 -> Beta 4 (sintética)
def _rewrite(game: Path, category: str, lang: str, transform) -> None:
    path = game / "base" / text_file_name(category, lang)
    table = load_text_table(path.read_bytes(), category, lang)
    path.write_bytes(build_text_table_bytes(TextTable(category, lang, table.version, transform(table.entries))))


def _as_106(game: Path) -> Path:
    """Build "1.0.6": ``page_7`` existe só no en (a Beta 3 o acrescentava ao slot)."""
    _rewrite(game, "common", "en", lambda e: e + [("page_7", "Page {color_text}7")])
    return game


def _update_to_107(game: Path) -> None:
    """Build "1.0.7": exe novo, ``page_7`` chega ao es e ``npc_talk_02`` engole ``npc_talk_03`` no en."""
    (game / "underkeep.exe").write_bytes(b"MZ\x00build 1.0.7\x00")
    _rewrite(game, "common", "es", lambda e: e + [("page_7", "Pagina {color_text}7")])
    _rewrite(game, "game", "en", lambda e: [(k, v + "\r\nnpc_talk_03 = [[Three revised" if k == "npc_talk_02" else v)
                                            for k, v in e])


def _project(game: Path, root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    base = game / "base"
    files = {text_file_name(c, lang): shadow.file_sha256(base / text_file_name(c, lang))
             for c in ("common", "game") for lang in ("en", "es")}
    project = {"schema": l10n.PROJECT_SCHEMA, "locale": "pt-BR", "reference_language": "en", "target_slot": "es",
               "pack": "base", "expected": {"exe_sha256": shadow.file_sha256(game / "underkeep.exe"),
                                            "files": files, "game_build": None}}
    (root / "project.json").write_text(json.dumps(project), encoding="utf-8")


def _tables(game: Path, category: str) -> tuple[dict[str, str], dict[str, str]]:
    base = game / "base"
    return tuple(load_text_table((base / text_file_name(category, lang)).read_bytes(), category, lang).as_dict()
                 for lang in ("en", "es"))  # type: ignore[return-value]


def _beta3_catalog(game: Path, root: Path) -> Path:
    _project(game, root)
    en, _ = _tables(game, "common")
    l10n.save_catalog(root / "common.json", l10n.Catalog("common", entries={
        "menu_ok": _entry("Velho {color_text}%1\\nfim", l10n.text_sha256(en["menu_ok"])),
        "page_7": _entry("Página {color_text}7", l10n.text_sha256(en["page_7"]), ADD)}))
    return root


def _beta4_catalog(game: Path, root: Path) -> Path:
    _project(game, root)
    en, _ = _tables(game, "common")
    game_en, _ = _tables(game, "game")
    l10n.save_catalog(root / "common.json", l10n.Catalog("common", entries={
        "menu_ok": _entry("Novo {color_text}%1\\nfim", l10n.text_sha256(en["menu_ok"])),
        "page_7": _entry("Página {color_text}7", l10n.text_sha256(en["page_7"]))}))
    breaks = {"code": "LINEBREAK_MISMATCH", "justification": "en engoliu a entrada seguinte (defeito de origem)"}
    l10n.save_catalog(root / "game.json", l10n.Catalog("game", entries={
        "npc_talk_02": _entry("Fala dois", l10n.text_sha256(game_en["npc_talk_02"]), breaks),
        "npc_talk_03": _entry("Fala três revista", shadow.ABSENT_SHA256, GAP)}))
    return root


@pytest.fixture
def docs(tmp_path: Path) -> Path:
    documents = tmp_path / "Documents"
    (documents / "Underkeep").mkdir(parents=True)
    (documents / "Underkeep" / "save_1").write_bytes(b"save sintetico")
    (documents / "Underkeep" / "game_config.txt").write_text("language es\n", encoding="utf-8")
    return documents


@pytest.fixture
def beta3_installed(fake_game: Path, docs: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Beta 3 instalada sobre a build "1.0.6", com um ID acrescentado ao slot."""
    root = _beta3_catalog(_as_106(fake_game), tmp_path / "beta3" / "pt-BR")
    monkeypatch.setattr(installer, "PATCH_NAME", BETA3)
    work = tmp_path / "tmp"
    work.mkdir()
    assert installer.install(fake_game, docs, root, execute=True, running=never_running, workdir=work).executed
    es = load_text_table((docs / "Underkeep/mods/base/base" / text_file_name("common", "es")).read_bytes(),
                         "common", "es")
    assert es.ids()[-1] == "page_7"  # a Beta 3 acrescentou o ID ao fim do slot
    monkeypatch.setattr(installer, "PATCH_NAME", BETA4)
    return root


def test_beta3_installer_refuses_the_107_build(fake_game: Path, docs: Path, beta3_installed: Path) -> None:
    _update_to_107(fake_game)
    before = shadow.hash_tree(docs)
    lines: list[str] = []
    code = installer.main(["--jogo", str(fake_game), "--documentos", str(docs), "--traducao", str(beta3_installed),
                           "--sim"], out=lines.append, running=never_running, pause=False)
    assert code == installer.EXIT_BLOCKED
    assert any("não suportada" in line for line in lines)
    assert shadow.hash_tree(docs) == before


def test_beta4_replaces_beta3_after_the_update(fake_game: Path, docs: Path, beta3_installed: Path,
                                               tmp_path: Path) -> None:
    _update_to_107(fake_game)
    game_before = shadow.hash_tree(fake_game)
    saves_before = {p: (docs / "Underkeep" / p).read_bytes() for p in ("save_1", "game_config.txt")}
    root = _beta4_catalog(fake_game, tmp_path / "beta4" / "pt-BR")
    lines: list[str] = []
    code = installer.main(["--jogo", str(fake_game), "--documentos", str(docs), "--traducao", str(root), "--sim"],
                          out=lines.append, running=never_running, pause=False)
    assert code == installer.EXIT_OK, lines
    assert any("Versão anterior removida" in line for line in lines)
    target = docs / "Underkeep" / "mods" / "base"
    manifest = shadow.read_manifest(target)
    assert manifest["patch"] == BETA4
    assert shadow.stale_against_game(manifest, fake_game) == []
    for category in ("common", "game"):
        original = load_text_table((fake_game / "base" / text_file_name(category, "es")).read_bytes(), category, "es")
        installed = load_text_table((target / "base" / text_file_name(category, "es")).read_bytes(), category, "es")
        assert installed.ids() == original.ids()  # nenhum acréscimo: o slot da 1.0.7 já tem todos os IDs
    es_common = load_text_table((target / "base" / text_file_name("common", "es")).read_bytes(), "common", "es")
    es_game = load_text_table((target / "base" / text_file_name("game", "es")).read_bytes(), "game", "es")
    assert es_common.as_dict()["page_7"] == "Página {color_text}7"
    assert es_game.as_dict()["npc_talk_02"] == "Fala dois"
    assert es_game.as_dict()["npc_talk_03"] == "Fala três revista"  # sem cair no espanhol
    assert shadow.hash_tree(fake_game) == game_before
    assert {p: (docs / "Underkeep" / p).read_bytes() for p in saves_before} == saves_before


def test_beta4_reinstall_and_uninstall_after_migration(fake_game: Path, docs: Path, beta3_installed: Path,
                                                       tmp_path: Path) -> None:
    _update_to_107(fake_game)
    root = _beta4_catalog(fake_game, tmp_path / "beta4" / "pt-BR")
    args = ["--jogo", str(fake_game), "--documentos", str(docs), "--traducao", str(root), "--sim"]
    assert installer.main(args, out=lambda _l: None, running=never_running, pause=False) == installer.EXIT_OK
    first = shadow.hash_tree(docs / "Underkeep" / "mods")
    lines: list[str] = []
    assert installer.main(args, out=lines.append, running=never_running, pause=False) == installer.EXIT_BLOCKED
    assert any("já está instalada" in line for line in lines)
    assert installer.uninstall(docs, execute=True, running=never_running).executed
    assert not (docs / "Underkeep" / "mods").exists()
    assert installer.main(args, out=lambda _l: None, running=never_running, pause=False) == installer.EXIT_OK
    assert shadow.hash_tree(docs / "Underkeep" / "mods") == first  # reinstalação idêntica
    assert (docs / "Underkeep" / "save_1").read_bytes() == b"save sintetico"


def test_migration_blocked_while_game_runs(fake_game: Path, docs: Path, beta3_installed: Path,
                                           tmp_path: Path) -> None:
    _update_to_107(fake_game)
    root = _beta4_catalog(fake_game, tmp_path / "beta4" / "pt-BR")
    before = shadow.hash_tree(docs)
    code = installer.main(["--jogo", str(fake_game), "--documentos", str(docs), "--traducao", str(root), "--sim"],
                          out=lambda _l: None, running=always_running, pause=False)
    assert code == installer.EXIT_BLOCKED
    assert shadow.hash_tree(docs) == before


def test_beta4_refuses_the_106_build(fake_game: Path, docs: Path, tmp_path: Path) -> None:
    """Instalador novo diante do jogo ainda não atualizado: recusa sem alterar nada."""
    _as_106(fake_game)
    updated = tmp_path / "game_107"
    shutil.copytree(fake_game, updated)
    _update_to_107(updated)
    root = _beta4_catalog(updated, tmp_path / "beta4" / "pt-BR")  # hashes da "1.0.7"
    before = shadow.hash_tree(docs)
    lines: list[str] = []
    code = installer.main(["--jogo", str(fake_game), "--documentos", str(docs), "--traducao", str(root), "--sim"],
                          out=lines.append, running=never_running, pause=False)
    assert code == installer.EXIT_BLOCKED
    assert any("não suportada" in line for line in lines)
    assert shadow.hash_tree(docs) == before


# ------------------------------------------------------------------ catálogo versionado
def test_versioned_catalog_targets_current_build() -> None:
    project = l10n.load_project(ROOT / "l10n" / "pt-BR" / "project.json")
    assert project.expected_build == "27473172"  # Underkeep 1.0.8 (Fase 2G)
    assert installer.VERSION == "0.1.0-beta.5"
    catalogs = l10n.load_catalogs(ROOT / "l10n" / "pt-BR")
    gaps = {(c, i) for c, cat in catalogs.items() for i, e in cat.entries.items() if e.is_reference_gap()}
    assert gaps == {("game", "lantern_finale_paladin_03")}
    assert all(catalogs[c].entries[i].source_sha256 == shadow.ABSENT_SHA256 for c, i in gaps)
    # As 5 entradas que a Beta 3 acrescentava ao slot existem no es desde a 1.0.7: nenhuma exceção sobrou.
    assert not [i for cat in catalogs.values() for i, e in cat.entries.items() if e.is_slot_addition()]
    for cat in catalogs.values():
        for entry in cat.entries.values():
            assert entry.review_status != "approved" or entry.origin not in ("ia:fase-2f", "ia:fase-2g")


@pytest.mark.skipif(not REAL_GAME.is_dir() or steam.game_build(REAL_GAME) != "27473172",
                    reason="instalação real ausente ou em outra build (ex.: CI)")
def test_versioned_catalog_validates_against_the_real_install() -> None:
    """Só leitura do jogo real: nenhum erro, e a única lacuna é a fala do paladino."""
    project = l10n.load_project(ROOT / "l10n" / "pt-BR" / "project.json")
    reference, slot = installer._game_tables(REAL_GAME, project)
    warnings: set[tuple[str, str]] = set()
    for category, catalog in l10n.load_catalogs(ROOT / "l10n" / "pt-BR").items():
        report = l10n.validate_l10n(catalog, reference[category], slot[category])
        assert report.ok, [i for i in report.errors][:5]
        warnings |= {(i.code, i.id) for i in report.issues}
    assert warnings == {("REFERENCE_GAP", "lantern_finale_paladin_03")}
    selection = l10n.select_changes(project, l10n.load_catalogs(ROOT / "l10n" / "pt-BR"), reference, slot,
                                    installer.POLICY)
    assert not [c for c in selection.changes if c.add]

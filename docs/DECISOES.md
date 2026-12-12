# Registro de decisões (ADR leve)

## ADR-000 — Fase investigativa
- Data: 2026-11-13
- Decisão: começar com auditoria somente leitura; não escolher formato/engine sem observação.
- Motivo: reduzir riscos técnicos e evitar corromper uma instalação recém-lançada.
- Status: aprovado como diretriz inicial do projeto.

## ADR-001 — Ferramentas
- Data: 2026-11-13
- Decisão: Claude Code + REA para análise; Python 3.11+ em scripts próprios; GitHub inicialmente privado.
- Status: diretriz inicial.

## ADR-002 — Acréscimo de IDs ausentes no slot `es`
- Data: 2026-11-19 (Fase 2A, Underkeep 1.0.6)
- Contexto: a build 26770834 trouxe 5 textos só no `en`, sem equivalente no `es`: `how_to_play_page_7` e `_8`
  (`common`) e `item_respec_potion`, `_desc` e `_feat` (`items`). O pack-sombra só substituía IDs já existentes no slot.
  Sem mudança, esses textos apareceriam em inglês, pelo fallback de chave observado na Fase 1B.
- Decisão: aceitar acréscimos ao fim da tabela do slot, só para entradas do catálogo com a exceção `MISSING_IN_SLOT`
  justificada. As travas são estas:
  - o ID precisa existir na referência `en` e não existir no slot nem em outra categoria do slot;
  - os IDs originais mantêm ordem e valor;
  - o resultado passa por round-trip;
  - o manifesto registra `add: true`.
- Evidência: o jogo já tolera conjuntos de chaves diferentes entre idiomas, por exemplo 98 IDs só no `es` em `game` e
  22 só no `en` em `common` (Fase 1B).
- Playtest: o mantenedor confirmou no jogo as páginas 7 e 8 do "Como jogar" e os textos da Poção do esquecimento
  (nome, descrição e efeito) em português, vistos numa loja. Ver `docs/VALIDACAO_BETA3.md`.
- Status: implementado na branch `update/underkeep-1.0.6` e confirmado em playtest.

## ADR-003 — Lacunas na referência `en` (`MISSING_IN_REFERENCE`)
- Data: 2026-12-12 (Fase 2F, Underkeep 1.0.7)
- Contexto: na build 27294428, o texto inglês `lantern_finale_paladin_02` (`game`) perdeu o fechamento `]]` e passou a
  engolir o ID seguinte, `lantern_finale_paladin_03`. O ID sumiu do `en`, mas continua no `es` e no roteiro do
  encontro que o exibe. Sem tratamento, o validador recusava a entrada (`UNKNOWN_ID`) e a fala apareceria em espanhol.
- Decisão: aceitar uma entrada cujo ID falta na referência só com a exceção `MISSING_IN_REFERENCE` justificada. As
  travas são estas:
  - o ID precisa existir no slot `es`; a entrada substitui o texto existente e nunca acrescenta IDs;
  - `source_sha256` é o hash de texto vazio, já que não há original inglês; tokens e comprimento são conferidos
    contra o texto do slot;
  - a exceção não combina com `MISSING_IN_SLOT` (erro `REFERENCE_GAP_INVALID`);
  - o validador emite o aviso `REFERENCE_GAP`, e o `compare_builds.py` conta a entrada à parte, não como órfã;
  - se o ID voltar ao `en`, a entrada fica desatualizada e o aviso `REFERENCE_GAP_OBSOLETE` pede a revisão.
- Na mesma fase, o aviso `SLOT_ADDITION_OBSOLETE` passou a acusar a exceção `MISSING_IN_SLOT` em um ID que já existe
  no slot. Os 5 acréscimos da ADR-002 passaram a existir no `es` da 1.0.7 e voltaram a ser substituições comuns.
- Status: implementado na branch `update/underkeep-1.0.7`, coberto por `tests/test_update_from_beta3.py`. Ainda sem
  playtest.

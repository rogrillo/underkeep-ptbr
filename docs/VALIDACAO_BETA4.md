# Validação da v0.1.0-beta.4

Registro consolidado em 12/12/2026. A versão foi **publicada em 12/12/2026** como *pre-release*
([página da release](https://github.com/rogrillo/underkeep-ptbr/releases/tag/v0.1.0-beta.4)), com os mesmos pacotes
validados aqui, **sem playtest no jogo** (seção 5):
- `Underkeep-PTBR-v0.1.0-beta.4-Windows.zip`, SHA-256 `03f603fa…9ce3`;
- `Underkeep-PTBR-v0.1.0-beta.4-SteamDeck.zip`, SHA-256 `cccb1ef9…44fe`.

Os tipos de evidência:

- **Playtest:** teste manual em hardware real, relatado pelo mantenedor. **Nenhum foi feito para a Beta 4 até
  agora** (seção 5).
- **Automático local:** testes `pytest`, testes de fumaça e simulações com os executáveis empacotados, na máquina de
  desenvolvimento (Windows 11, Python 3.13). O jogo instalado foi só lido, e todas as pastas Documentos usadas eram
  sintéticas.
- **CI:** GitHub Actions do Pull Request #4 (seção 3).

A versão visa **somente a build Steam 27294428** (Underkeep 1.0.7). O instalador recusa outras builds, inclusive a
26770834 (1.0.6).

## 1. Build e formatos do jogo (automático local)

| Verificação | Resultado |
|---|---|
| Build no `appmanifest_2411200.acf` | 27294428 |
| SHA-256 do `underkeep.exe` | `97d0124c…bc15`, registrado em `l10n/pt-BR/project.json` |
| Inventário 1.0.6 → 1.0.7 (só caminhos, tamanhos e hashes) | 884 arquivos nas duas builds; 0 acrescentados, 0 removidos, 48 alterados (executável, bancos `.db`, texturas, níveis, definições, 26 tabelas de texto, 1 áudio) |
| Leitura e regravação dos arquivos do jogo 1.0.7 | 107/107 `.rfile` e 22/22 `.db` idênticos byte a byte |
| `gate-unchanged` (estrutura das tabelas de texto) | 28/28; versão do formato inalterada; ordem relativa dos IDs inalterada |
| Hashes em `project.json` | conferidos contra o inventário e contra o disco: `underkeep.exe`, `_rfile.db` e as 8 tabelas `en`/`es` |

## 2. Catálogo e pack-sombra (automático local)

| Verificação | Resultado |
|---|---|
| Comparação de textos 1.0.6 → 1.0.7 (`compare_builds.py`) | `en`: 5 IDs novos, 1 removido, 502 alterados, 0 movidos ou renomeados. Os textos de `items` e `skills` em inglês não mudaram |
| Catálogo | **5.801 de 5.801** entradas traduzíveis; as 60 exclusões são as mesmas da Beta 3 |
| Validador (`l10n-validate`) | OK, 0 erros. Único aviso: `REFERENCE_GAP` em `game/lantern_finale_paladin_03`, esperado (seção 4) |
| Pack-sombra gerado da instalação 1.0.7 | íntegro e compatível (`shadow-verify`); 861 arquivos, dos quais só os 4 de texto `es` diferem do jogo |
| Slot `es` | mesmos IDs, na mesma ordem do original; 0 acréscimos e 0 IDs repetidos |
| Recurso em inglês no lugar do português | nenhum novo. Ficam como antes os 22 IDs de `common` que existem só no inglês e são marcados para não serem localizados, e os 98 IDs de `game` que existem só no `es` e o jogo não usa |

O pack-sombra da Beta 3 não foi reaproveitado: a Beta 4 gera um pack novo a partir dos arquivos 1.0.7 do jogador.

## 3. Instaladores (automático local, pacotes candidatos)

| Pacote ou cenário | Resultado |
|---|---|
| `Underkeep-PTBR-v0.1.0-beta.4-Windows.zip` | **18/18** verificações (`scripts/smoke_test_release.py`): executável sem Python no PATH, detecção, bloqueios (versão incompatível, pasta inexistente, sem Documentos, `mods/base` desconhecido), instalação, aviso de outro mod, duplicata recusada, status, desinstalação adulterada recusada, desinstalação, jogo preservado |
| `Underkeep-PTBR-v0.1.0-beta.4-SteamDeck.zip` | **14/14** verificações (`scripts/smoke_test_steamdeck.py`); pack instalado **idêntico hash a hash** ao do instalador Windows |
| Conteúdo dos pacotes | auditoria automática do `build_release.py` aprovada: nenhum arquivo do jogo, versão `0.1.0-beta.4` em `VERSAO.txt` e `LEIA-ME.txt` |
| Suíte `pytest` local | **235 aprovados, 3 pulados, 0 falhas.** Os pulados exigem links simbólicos ou `unzip` do Linux |
| CI (GitHub Actions), [execução 49019066165](https://github.com/rogrillo/underkeep-ptbr/actions/runs/49019066165), commit `ffcebed` (PR #4) | **aprovado** nos três jobs: `tests (3.11)` e `tests (3.13)` no Windows, 235 aprovados e 3 pulados cada; `linux`, 236 aprovados e 2 pulados. O push da branch (execução 49019039701) também passou |

### Atualização com a Beta 3 instalada

Cenário: um jogador tem a Beta 3 instalada, a Steam atualiza o jogo para a 1.0.7 e ele executa a Beta 4.

| Verificação | Evidência | Resultado |
|---|---|---|
| Teste sintético (`tests/test_update_from_beta3.py`) | jogo e Documentos sintéticos | aprovado: a Beta 3 recusa a 1.0.7; a Beta 4 substitui a Beta 3 sem deixar texto em espanhol nem em inglês; uma segunda instalação é recusada como duplicata; desinstalar e reinstalar dá um pack idêntico; tudo é bloqueado com o jogo aberto; a Beta 4 recusa a 1.0.6; saves e jogo preservados |
| `Instalar-Underkeep-PTBR.exe --status` da Beta 3 publicada | executável real, pasta Documentos sintética com o pack da Beta 3 e o jogo 1.0.7 | avisa que o jogo mudou desde a instalação |
| Instalador da Beta 3 publicada | idem | recusa a 1.0.7 (executável, build e 6 tabelas de texto diferentes) sem alterar nada |
| `--status` e `--verificar` da Beta 4 | idem | apontam a outra versão instalada e o jogo alterado; `--verificar` não alterou nenhum arquivo |
| Instalador da Beta 4 | idem, com um save, um `game_config.txt` e outro mod sintéticos | removeu a Beta 3 e instalou a Beta 4 em 13,6 s (5.801 textos); save, configuração e o outro mod preservados |
| Desinstalador da Beta 4 | idem | removeu só `mods/base`; save, configuração e o outro mod preservados |
| Desinstalador da Beta 3 publicada, depois da atualização do jogo | idem | removeu só o pack da Beta 3; o resto preservado |

A remoção da Beta 3 usa o manifesto dela. O instalador da Beta 4 continua recusando `mods/base` de outro mod, o jogo
aberto e builds diferentes de 27294428.

## 4. Decisões técnicas desta versão

- **Texto que sumiu do inglês por defeito do original.** Na 1.0.7, `lantern_finale_paladin_02` perdeu o fechamento
  `]]` e engoliu `lantern_finale_paladin_03`. O ID continua no espanhol e no roteiro do encontro. A entrada foi
  mantida com a exceção nova `MISSING_IN_REFERENCE`, para a fala não aparecer em espanhol (ADR-003 em
  [DECISOES.md](DECISOES.md)).
- **Acréscimos ao slot espanhol não são mais necessários.** As 5 entradas da Beta 3 com `MISSING_IN_SLOT` (páginas 7 e
  8 do "Como jogar" e os três textos da Poção do esquecimento) existem no `es` original da 1.0.7 e voltaram a ser
  substituições comuns.
- `enter_red_mausoleum_intro_01` tem a primeira frase repetida no inglês da 1.0.7, com um `[[` solto. A tradução
  segue o texto pretendido, sem a repetição, com nota de contexto.

## 5. Revisão editorial e playtest pendentes

- **Playtest no Windows e no Steam Deck com o Underkeep 1.0.7:** instalação, jogo traduzido e desinstalação. Não feito.
- **Atualização com a Beta 3 realmente instalada** numa pasta Documentos real, no Windows e no Steam Deck. Coberta só
  pelos testes automáticos e pela simulação da seção 3.
- **Textos novos da 1.0.7 vistos no jogo:** dica, comando e tutorial da troca de arma, a linha de dano contra
  mortos-vivos e o rótulo Brenna no mapa.
- **Fala `lantern_finale_paladin_03`** (desfecho da lanterna, fala do paladino): confirmar que aparece em português.
- Se os rótulos encurtados "Crítico corpo a corpo" e "Crítico à distância" e os textos revisados cabem na tela.
- **Revisão humana** de 256 entradas, todas `translated`/`pending`:
  - 5 novas;
  - 251 com texto PT novo ou alterado: 248 retraduzidas porque o inglês mudou, 2 encurtadas porque o espanhol
    encurtou e a fala com lacuna na referência.
  - Outras 252 entradas tiveram o inglês alterado só na forma (pontuação, maiúsculas, retoques). O texto PT foi
    conferido e mantido; só o hash da referência foi atualizado.
- Todos os caminhos narrativos e finais; Windows 10 e distribuições Linux além do SteamOS.

## 6. Publicação

| Verificação | Resultado |
|---|---|
| Merge | PR #4 no commit `aaf1ff08b0cb2369e5a2a5e0fa7655fa1cdfd212` da `main`, com a mesma árvore de `ffcebed` (o commit aprovado no CI) |
| Tag | `v0.1.0-beta.4` → `aaf1ff0` |
| Release | publicada em 12/12/2026 (16:58, horário de Brasília) como *pre-release*, não rascunho; página acessível sem login |
| Assets | 4: os dois ZIPs e os dois `.sha256`. Baixados da página pública: `sha256sum -c` OK e idênticos byte a byte aos pacotes validados acima |
| Arquivos do jogo nos pacotes | nenhum: só `.exe` do instalador, `.json`, `.py`, `.sh` e `.txt`; nenhum arquivo com hash igual ao de um arquivo da instalação 1.0.7 |

| Arquivo | SHA-256 |
|---|---|
| `Underkeep-PTBR-v0.1.0-beta.4-Windows.zip` | `03f603fa04604f6af535909b1cbf28b88c5603897c52e8dbcd44b93d47879ce3` |
| `Underkeep-PTBR-v0.1.0-beta.4-SteamDeck.zip` | `cccb1ef9632ca22fcdd3f4ee7561962a5019ba7ea304fe4f6e52fc9d3a1f44fe` |

A Beta 4 foi publicada **sem playtest e sem a revisão humana** das entradas novas e alteradas, por decisão do
mantenedor. As pendências da seção 5 continuam valendo.

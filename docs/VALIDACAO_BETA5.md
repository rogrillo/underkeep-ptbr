# Validação da v0.1.0-beta.5

Registro consolidado em 21/12/2026. A versão foi **publicada em 21/12/2026** como *pre-release*
([página da release](https://github.com/rogrillo/underkeep-ptbr/releases/tag/v0.1.0-beta.5)), com os mesmos pacotes
validados aqui, **sem playtest no jogo** (seção 5):
- `Underkeep-PTBR-v0.1.0-beta.5-Windows.zip`, SHA-256 `36d84677…36b5`;
- `Underkeep-PTBR-v0.1.0-beta.5-SteamDeck.zip`, SHA-256 `67a303fc…a5f6`.

Os tipos de evidência:

- **Playtest:** teste manual em hardware real, relatado pelo mantenedor. **Nenhum foi feito para a Beta 5 até
  agora** (seção 5).
- **Automático local:** testes `pytest`, testes de fumaça e simulações com os executáveis empacotados, na máquina de
  desenvolvimento (Windows 11, Python 3.13). O jogo instalado foi só lido, e todas as pastas Documentos usadas eram
  sintéticas.
- **CI:** GitHub Actions do Pull Request #6 (seção 3).

A versão visa **somente a build Steam 27473172** (Underkeep 1.0.8). O instalador recusa outras builds, inclusive a
27294428 (1.0.7).

## 1. Build e formatos do jogo (automático local)

| Verificação | Resultado |
|---|---|
| Build no `appmanifest_2411200.acf` | 27473172 (versão 1.0.8, conforme o executável) |
| SHA-256 do `underkeep.exe` | `9b60a348…836d`, registrado em `l10n/pt-BR/project.json` |
| Inventário 1.0.7 → 1.0.8 (só caminhos, tamanhos e hashes) | 884 → 893 arquivos; 9 acrescentados (sons e uma textura do evento de Natal), 0 removidos, 57 alterados (executável, bancos `.db`, texturas, níveis, definições e as 28 tabelas de texto) |
| Leitura e regravação dos arquivos do jogo 1.0.8 | 107/107 `.rfile` e 22/22 `.db` idênticos byte a byte |
| `gate-unchanged` (estrutura das tabelas de texto) | 28/28; versão do formato inalterada |
| Hashes em `project.json` | conferidos contra o inventário e contra o disco: `underkeep.exe`, `_rfile.db` e as 8 tabelas `en`/`es` |

## 2. Catálogo e pack-sombra (automático local)

| Verificação | Resultado |
|---|---|
| Comparação de textos 1.0.7 → 1.0.8 (`compare_builds.py`) | `en`: 56 IDs novos (interface 2, diálogos e narrativa 12, itens 38, habilidades 4), 0 removidos, 1 alterado, 0 movidos ou renomeados, 0 mudanças de tokens. Todos os IDs novos já existem no slot `es` |
| Catálogo | **5.857 de 5.857** entradas traduzíveis; as 60 exclusões são as mesmas da Beta 4 |
| Validador (`l10n-validate`) | OK, 0 erros. Único aviso: `REFERENCE_GAP` em `game/lantern_finale_paladin_03`, o mesmo da Beta 4 (o inglês da 1.0.8 ainda não tem esse ID) |
| Pack-sombra gerado da instalação 1.0.8 | íntegro e compatível (`shadow-verify`); 870 arquivos, dos quais só os 4 de texto `es` diferem do jogo |
| Slot `es` | mesmos IDs, na mesma ordem do original; 0 acréscimos |
| Recurso em inglês no lugar do português | nenhum novo. Ficam como antes os 22 IDs de `common` que existem só no inglês e são marcados para não serem localizados, e os IDs de `game` que existem só no `es` e o jogo não usa |

## 3. Instaladores (automático local, pacotes candidatos)

| Pacote ou cenário | Resultado |
|---|---|
| `Underkeep-PTBR-v0.1.0-beta.5-Windows.zip` | **18/18** verificações (`scripts/smoke_test_release.py`), em 28 s |
| `Underkeep-PTBR-v0.1.0-beta.5-SteamDeck.zip` | **14/14** verificações (`scripts/smoke_test_steamdeck.py`); pack instalado **idêntico hash a hash** ao de uma instalação limpa pelo instalador Windows |
| Conteúdo dos pacotes | auditoria automática do `build_release.py` aprovada: nenhum arquivo do jogo, versão `0.1.0-beta.5` em `VERSAO.txt` e `LEIA-ME.txt` |
| Suíte `pytest` local | **239 aprovados, 3 pulados, 0 falhas**, incluindo a validação do catálogo contra a instalação 1.0.8 real (só leitura). Os pulados exigem links simbólicos ou `unzip` do Linux |
| CI (GitHub Actions), [execução 50933329326](https://github.com/rogrillo/underkeep-ptbr/actions/runs/50933329326), commit `7c820f9` (PR #6) | **aprovado** nos três jobs: `tests (3.11)` e `tests (3.13)` no Windows, 239 aprovados e 3 pulados cada; `linux`, 240 aprovados e 2 pulados. O push da branch (execução 50933284801) também passou |

### Atualização com a Beta 4 instalada

Cenário: um jogador tem a Beta 4 instalada, a Steam atualiza o jogo para a 1.0.8 e ele executa a Beta 5. Executáveis
reais da Beta 4 publicada e da Beta 5 candidata, numa pasta Documentos sintética com o pack da Beta 4, um save, um
`game_config.txt` e outro mod.

| Verificação | Resultado |
|---|---|
| `--status` da Beta 4 | avisa que o jogo mudou desde a instalação |
| Instalador da Beta 4 | recusa a 1.0.8 (executável, build e 8 tabelas de texto diferentes) sem alterar nada |
| `--status` e `--verificar` da Beta 5 | apontam a outra versão instalada e o jogo alterado; nada foi alterado |
| Instalador da Beta 5 | removeu a Beta 4 e instalou a Beta 5 em 12 s (5.857 textos); save, configuração e o outro mod preservados |
| Pack migrado × instalação limpa | idênticos, exceto o registro `ukloc_install.json` (`created_mods_dir: false`, porque `mods/` já existia com o outro mod), como na Beta 4 |
| Desinstalador da Beta 5 | removeu só `mods/base`; save, configuração e o outro mod preservados |
| Desinstalador da Beta 4 publicada, depois da atualização | também remove a tradução instalada pela Beta 5 (a remoção usa o manifesto, comum às versões) e só ela; o resto preservado |

## 4. Decisões editoriais desta versão

- **Referências culturais dos itens de Natal:** nomes consagrados no Brasil quando existem (o Um Anel, a Varinha das
  Varinhas, Gélido Lamento, Ajudante de Papai Noel, Rodolfo); "Yippee-Ki-Yay" e "Expecto Snowtronum" ficam no original,
  como em todas as línguas do jogo (exceção `UNTRANSLATED`). Lista em [GLOSSARIO.md](GLOSSARIO.md), seção "Adições da
  Fase 2G".
- **Grgla** continua falando em 3ª pessoa e com frases curtas; "fishy" virou "peixinho".
- **Frase repetida do mausoléu** (`enter_red_mausoleum_intro_01`): o inglês da 1.0.8 corrigiu o defeito da 1.0.7. A
  tradução já seguia o texto pretendido e foi mantida; só o hash da referência mudou.

## 5. Revisão editorial e playtest pendentes

- **Playtest no Windows e no Steam Deck com o Underkeep 1.0.8:** instalação, jogo traduzido e desinstalação. Não feito.
- **Atualização com a Beta 4 realmente instalada** numa pasta Documentos real. Coberta só pelos testes automáticos e
  pela simulação da seção 3.
- **Textos do evento de Natal vistos no jogo:** itens, habilidade, cena da carpa com Grgla, inimigo e os comandos de
  troca de herói. Conferir se os nomes longos de item cabem na tela.
- **Revisão humana** das 56 entradas novas, todas `translated`/`pending`, origem `ia:fase-2g`. Continuam pendentes as
  256 entradas novas ou alteradas da Beta 4 (origem `ia:fase-2f`).
- Todos os caminhos narrativos e finais; Windows 10 e distribuições Linux além do SteamOS.

## 6. Publicação

| Verificação | Resultado |
|---|---|
| Merge | PR #6 no commit `3fedf14bd125612e8e15a40656ac6c3c09e77c0e` da `main`, com a mesma árvore de `7c820f9` (o commit aprovado no CI) |
| Tag | `v0.1.0-beta.5` → `3fedf14` |
| Release | publicada em 21/12/2026 (21:18, horário de Brasília) como *pre-release*, não rascunho; página acessível sem login |
| Assets | 4: os dois ZIPs e os dois `.sha256`. Baixados da página pública: `sha256sum -c` OK e idênticos byte a byte aos pacotes validados acima |
| Arquivos do jogo nos pacotes | nenhum: só `.exe` do instalador, `.json`, `.py`, `.sh` e `.txt`; nenhum arquivo com hash igual ao de um arquivo da instalação 1.0.8 |

| Arquivo | SHA-256 |
|---|---|
| `Underkeep-PTBR-v0.1.0-beta.5-Windows.zip` | `36d84677fbe99880b561c77e851de0a578791085f5b16e9ab06f9856f23836b5` |
| `Underkeep-PTBR-v0.1.0-beta.5-SteamDeck.zip` | `67a303fcbe5bc3d3d14e32dad43abdd74ec533a4c4c17698a6a8908d04a7f5a6` |

A Beta 5 foi publicada **sem playtest e sem a revisão humana** das entradas novas, a pedido do mantenedor. As
pendências da seção 5 continuam valendo.

# Changelog

Histórico de mudanças por versão do Underkeep PT-BR. Notas para jogadores: [RELEASE_NOTES.md](RELEASE_NOTES.md).

## [Não lançado]

- Documentação atualizada para a Beta 5 publicada: README (aviso, status, plataformas e download), notas de
  versão, nota de atualização da 1.0.8, guia de instalação, guia do Steam Deck e validação da Beta 5 (publicação, CI
  e hashes conferidos na página da release).
- Texto publicado da GitHub Release da Beta 5 registrado em `release/GITHUB_RELEASE_v0.1.0-beta.5.md`.

## [0.1.0-beta.5] — 21/12/2026

Compatível com o **Underkeep 1.0.8** (Steam build 27473172), a atualização do evento de Natal. Publicada como
*pre-release*: [página da release](https://github.com/rogrillo/underkeep-ptbr/releases/tag/v0.1.0-beta.5). **Ainda sem playtest no Underkeep
1.0.8**: foi publicada com os testes automatizados, de instalação e o CI aprovados.

### Adaptação ao Underkeep 1.0.8

A Beta 4 continua disponível, mas só funciona no Underkeep 1.0.7 (build 27294428).

- **Build 27473172:** `project.json` com o SHA-256 do executável e das tabelas de texto `en`/`es` da 1.0.8, conferidos
  contra o inventário e o disco. Os formatos não mudaram: 107/107 `.rfile` e 22/22 `.db` com round-trip byte a byte.
- **Catálogo** atualizado para 5.857 de 5.857 textos traduzíveis (interface 1.110, diálogos e narrativa 3.549, itens
  881, habilidades 317):
  - 56 entradas novas do evento de Natal: 19 itens (38 textos), a habilidade Expecto Snowtronum (4), a cena de Grgla
    com a carpa (11), o inimigo Surpresa desagradável e os comandos de troca de posição do herói (2);
  - `enter_red_mausoleum_intro_01`: o inglês corrigiu a frase repetida da 1.0.7; tradução mantida, hash atualizado;
  - nenhuma mudança de tokens, nenhum acréscimo ao slot `es` e nenhum aviso de comprimento novo;
  - as entradas novas aguardam revisão humana (origem `ia:fase-2g`).
- **Instalador** `0.1.0-beta.5`: recusa builds diferentes de 27473172, inclusive a 1.0.7; com a Beta 4 instalada,
  oferece removê-la antes de instalar. `VERSAO.txt` diz que esta versão ainda não teve playtest.
- **Testes novos** (`tests/test_update_108.py`): entradas da 1.0.8 pendentes de revisão, exceções `UNTRANSLATED` só
  nos nomes-paródia e tokens de formatação dos textos com placeholders. O teste contra a instalação real passou a
  mirar a build 27473172.
- **Validação** ([docs/VALIDACAO_BETA5.md](docs/VALIDACAO_BETA5.md)): suíte 239 aprovados e 3 pulados; testes de
  fumaça Windows 18/18 e Steam Deck 14/14; migração simulada com os executáveis reais da Beta 4 e da Beta 5; CI do PR #6
  aprovado no commit `7c820f9` (Windows 3.11 e 3.13: 239 aprovados e 3 pulados cada; Linux: 240 aprovados e 2
  pulados). Playtest pendente.
- **Documentação:** nota para jogadores da Beta 4 ([docs/ATUALIZACAO_1.0.8.md](docs/ATUALIZACAO_1.0.8.md)), notas de
  versão, glossário (adições da Fase 2G), modelos de issue, `LEIA-ME.txt` dos pacotes e rascunho da GitHub Release
  (`release/GITHUB_RELEASE_v0.1.0-beta.5.md`).

### Documentação publicada após a Beta 4

- Documentação atualizada para a Beta 4 publicada: README (status, compatibilidade, plataformas e download), notas de
  versão, nota de atualização da 1.0.7, guia de instalação, guia do Steam Deck e validação da Beta 4 (publicação, CI
  e hashes conferidos na página da release).
- Texto publicado da GitHub Release da Beta 4 registrado em `release/GITHUB_RELEASE_v0.1.0-beta.4.md`.

## [0.1.0-beta.4] — 12/12/2026

Compatível com o **Underkeep 1.0.7** (Steam build 27294428). Publicada como *pre-release*:
[página da release](https://github.com/rogrillo/underkeep-ptbr/releases/tag/v0.1.0-beta.4). **Ainda sem playtest no
Underkeep 1.0.7**: foi publicada com os testes automatizados, de instalação e o CI aprovados.

### Adaptação ao Underkeep 1.0.7

A Beta 3 continua disponível, mas só funciona no Underkeep 1.0.6 (build 26770834).

- **Build 27294428:** `project.json` com o SHA-256 do executável e das tabelas de texto `en`/`es` da 1.0.7, conferidos
  contra o inventário e o disco. Os formatos não mudaram: 107/107 `.rfile` e 22/22 `.db` com round-trip byte a byte.
- **Catálogo** atualizado para 5.801 de 5.801 textos traduzíveis (interface 1.108, diálogos e narrativa 3.537, itens
  843, habilidades 313):
  - 5 entradas novas: troca de arma (dica, comando e tutorial), dano adicional contra mortos-vivos e o rótulo Brenna
    no mapa;
  - 248 entradas retraduzidas porque o inglês mudou (238 de diálogos e narrativa, 10 de interface, entre elas o
    tooltip de Constituição, que voltou a ter título);
  - 252 entradas com mudança só de forma no inglês: tradução conferida e mantida, hash atualizado;
  - 2 rótulos de crítico na ficha encurtados porque o espanhol encurtou;
  - 7 exceções `LENGTH_OVER_SLOT` justificadas onde o espanhol encurtou e o texto PT não mudou;
  - as entradas novas e alteradas aguardam revisão humana.
- **Exceção `MISSING_IN_REFERENCE`** (ADR-003): mantém traduzido um ID que sumiu do inglês por defeito de marcação, mas
  continua no espanhol e no jogo (`lantern_finale_paladin_03`). O validador confere a entrada contra o texto do slot
  e emite o aviso `REFERENCE_GAP`; `compare_builds.py` a conta à parte.
- **Novos avisos** `SLOT_ADDITION_OBSOLETE` e `REFERENCE_GAP_OBSOLETE`, e o erro `REFERENCE_GAP_INVALID`.
- Os 5 acréscimos ao slot da Beta 3 (`MISSING_IN_SLOT`) existem no espanhol da 1.0.7 e voltaram a ser substituições
  comuns. O pack-sombra da 1.0.7 tem 0 acréscimos.
- **Instalador** `0.1.0-beta.4`: recusa builds diferentes de 27294428, inclusive a 1.0.6; com a Beta 3 instalada,
  oferece removê-la antes de instalar. `LEIA-ME.txt` dos dois pacotes explica a atualização.
- **`VERSAO.txt`** diz que esta versão ainda não teve playtest.
- **Testes novos** (`tests/test_update_from_beta3.py`): lacunas na referência, exceções obsoletas, migração Beta 3 →
  Beta 4 com jogo e Documentos sintéticos, e validação do catálogo contra a instalação 1.0.7 real (só leitura).
- **Validação** ([docs/VALIDACAO_BETA4.md](docs/VALIDACAO_BETA4.md)): suíte 235 aprovados e 3 pulados; testes de
  fumaça Windows 18/18 e Steam Deck 14/14; migração simulada com os executáveis reais da Beta 3 e da Beta 4; CI do PR #4
  aprovado no commit `ffcebed` (Windows 3.11 e 3.13: 235 aprovados e 3 pulados cada; Linux: 236 aprovados e 2
  pulados). Playtest pendente.
- **Documentação:** nota para jogadores da Beta 3 ([docs/ATUALIZACAO_1.0.7.md](docs/ATUALIZACAO_1.0.7.md)), README,
  notas de versão, glossário (adições da Fase 2F), guia de desenvolvimento, ADR-003, modelos de issue e rascunho da
  GitHub Release (`release/GITHUB_RELEASE_v0.1.0-beta.4.md`).

### Documentação publicada após a Beta 3

- Documentação atualizada para a Beta 3 publicada: README (status, download, plataformas, aviso de compatibilidade),
  notas de versão, nota de atualização da 1.0.6, guia de instalação e validação da Beta 3.
- Texto publicado da GitHub Release da Beta 3 registrado em `release/GITHUB_RELEASE_v0.1.0-beta.3.md`.

## [0.1.0-beta.3] — 19/11/2026

Compatível com o **Underkeep 1.0.6** (Steam build 26770834). Publicada como *pre-release*:
[página da release](https://github.com/rogrillo/underkeep-ptbr/releases/tag/v0.1.0-beta.3).

### Repositório único

Este repositório passa a ser a única fonte do projeto. Não há mais exportação a partir de outro repositório.

- **[docs/FLUXO_DE_TRABALHO.md](docs/FLUXO_DE_TRABALHO.md):** fluxo de branch, revisão, commits, CI e release, e guia do
  VS Code.
- **`UKLOC_LOCAL_DIR`:** extrações, packs-sombra e inventários podem ficar numa pasta fora do repositório. Uma pasta
  dentro dele é recusada.
- **Auditoria de publicação:**
  - bloqueia material interno em qualquer pasta (`CLAUDE.md`, relatórios `FASE_*.md`, `.local/`, entre outros);
  - bloqueia metadados em capturas de tela: PNG só com `IHDR`/`PLTE`/`IDAT`/`IEND`; JPEG e WebP sem EXIF, XMP, IPTC ou
    comentários.
- **`scripts/audit_inventory.py`:** inventário só com metadados da instalação, usado para comparar builds quando o jogo
  é atualizado.
- **`.gitignore`:** ignora `.local/`, `CLAUDE.md`, `.claude/` e configurações pessoais do VS Code.

### Adaptação ao Underkeep 1.0.6

A Beta 2 continua disponível, mas só funciona no Underkeep 1.0.5 (build 26592006).

- **Homologação** ([docs/VALIDACAO_BETA3.md](docs/VALIDACAO_BETA3.md)):
  - o mantenedor confirmou instalação e jogo no Underkeep 1.0.6 no Windows e no Steam Deck, e o bloqueio em uma build
    antiga;
  - testes de fumaça dos pacotes finais aprovados: Windows 18/18 e Steam Deck 14/14;
  - playtest adicional: páginas 7 e 8 do "Como jogar" e textos da Poção do esquecimento (vistos numa loja) em
    português, o que confirma os cinco textos acrescentados ao slot espanhol;
  - CI do PR #2 aprovado no commit `6a5f935`: Linux 221 aprovados e 1 pulado; Windows (Python 3.11 e 3.13) 220
    aprovados e 2 pulados cada;
  - o documento lista o que o playtest não comprovou explicitamente, como o uso da poção.
- **`VERSAO.txt` dos pacotes** separa o que foi testado no playtest da beta.3 e o que vem de playtests anteriores.
- **Galeria do README:** captura nova do menu principal no Underkeep 1.0.6, sem metadados; as legendas dizem a versão
  de cada imagem.
- **Nota para jogadores da Beta 2** ([docs/ATUALIZACAO_1.0.6.md](docs/ATUALIZACAO_1.0.6.md)): desinstale a Beta 2
  antes de jogar a 1.0.6. O README e as notas da Beta 2 avisam disso.
- **Catálogo** atualizado para a build 26770834:
  - 10 entradas novas: duas páginas do "Como jogar", a Poção do esquecimento e os nomes no mapa da cidade;
  - 18 entradas retraduzidas porque o original mudou: atributos, classes, criação do herói, críticos e
    Manto das sombras;
  - o Cajado do trovão foi movido de `skills` para `items`, como no jogo;
  - total: 5.796 de 5.796 textos traduzíveis. As entradas novas e alteradas aguardam revisão humana.
- **Pack-sombra:** pode acrescentar ao slot `es` textos que o jogo novo só traz em inglês. Isso exige a exceção
  `MISSING_IN_SLOT` justificada na entrada. Os IDs originais não mudam de ordem nem de valor. Detalhes em
  `docs/DECISOES.md` (ADR-002).
- **`scripts/compare_builds.py`:** compara a localização de duas builds e o catálogo. O relatório traz só IDs,
  contagens e hashes.
- **Testes novos:** acréscimos ao slot e atualização a partir de uma Beta anterior (jogo atualizado, instalador antigo
  recusando, instalador novo substituindo, jogo aberto, mods de terceiros).
- Glossário, guia de desenvolvimento (procedimento para atualizações do jogo) e modelos de issue atualizados.

### Documentação e ferramentas publicadas entre a Beta 2 e a Beta 3

- README com uma galeria de 4 capturas de tela do jogo em português (`assets/screenshots/`): menu, missões, ficha do
  personagem e itens.
- Auditoria de publicação:
  - aceita imagens só em `assets/screenshots/`, com até 1 MB cada;
  - passa a enxergar todos os caminhos de arquivos com conteúdo idêntico.
- O teste do pacote Steam Deck extraído é pulado quando o Underkeep está aberto na máquina, porque o instalador
  recusa instalar com o jogo aberto.
  - **Melhoria futura:** tornar esse teste independente da detecção real de processos (por exemplo, simulando a
    detecção), sem mudar o comportamento do instalador.

## [0.1.0-beta.2] — 16/11/2026 — primeira beta pública

- **Pacote Steam Deck** (`Underkeep-PTBR-v0.1.0-beta.2-SteamDeck.zip`):
  - launcher `Instalador-Underkeep-PTBR.sh` que usa o Python do SteamOS, sem `sudo` e sem instalar programas;
  - janela de instalação em `kdialog` (com `zenity` como alternativa), com instalar, verificar, ver o estado e
    desinstalar;
  - detecção automática do jogo e do prefixo Proton, inclusive no microSD, perguntando quando há mais de uma opção;
  - modo terminal como alternativa.
- **Segurança no Linux:**
  - detecta o jogo aberto, inclusive pelo Proton;
  - recusa destinos que sejam links simbólicos;
  - verifica permissão de escrita.
- **Pacotes reproduzíveis:** ZIPs com caminhos POSIX e permissões Unix, e auditoria automática (arquivos do jogo,
  dados pessoais, caches, fins de linha, licenças, versão).
- **Licenças:** MIT para o código; CC BY-NC-SA 4.0 para traduções e documentação, sem nenhum direito sobre o jogo;
  aviso legal nos pacotes.
- **Validação:**
  - Windows 11: ciclo completo;
  - Steam Deck: ciclo completo pela janela `kdialog`;
  - CI no Windows (Python 3.11 e 3.13) e no Linux.

  Detalhes em [docs/VALIDACAO_BETA2.md](docs/VALIDACAO_BETA2.md).
- **Auditoria de publicação** (`scripts/audit_publication.py`): procura arquivos do jogo, credenciais, dados pessoais e
  texto original no histórico Git e na árvore de trabalho.
- **Tradução:** igual à da 0.1.0-beta.1.

## [0.1.0-beta.1] — release candidata (não publicada)

- **Tradução integral:** 5.786 de 5.786 textos traduzíveis.
  - Diálogos e narrativa: 3.531, incluindo todos os finais.
  - Interface: 1.102.
  - Itens: 838.
  - Habilidades: 315.
- Enigmas adaptados com as respostas preservadas; nomes de itens e habilidades consistentes no jogo todo.
- **Instalador para Windows** (`.exe`, sem precisar de Python):
  - detecta a Steam;
  - confere build e hashes;
  - gera a tradução a partir dos arquivos do próprio jogador;
  - instala só em `Documentos\Underkeep\mods\base`;
  - desinstala pelo manifesto.
- **Ferramentas de localização em Python:**
  - leitura e regravação exata dos formatos de texto do jogo;
  - catálogo com hashes e estados de revisão;
  - validador de marcação, glifos e comprimento;
  - pack-sombra transacional.
- Guia de localização, glossário e modelos de contribuição.

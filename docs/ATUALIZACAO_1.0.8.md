# Underkeep 1.0.8 e a tradução PT-BR

Nota para quem usa a **Underkeep PT-BR v0.1.0-beta.4**.

> **A Beta 5, compatível com o Underkeep 1.0.8, já está disponível:**
> [Underkeep PT-BR v0.1.0-beta.5](https://github.com/rogrillo/underkeep-ptbr/releases/tag/v0.1.0-beta.5).
> Ela ainda não teve playtest no jogo; veja a seção [Beta 5](#beta-5-para-o-underkeep-108).

## O que aconteceu

O Underkeep recebeu a atualização **1.0.8**, build Steam **27473172**, com um **evento de Natal**. A Beta 4 da
tradução foi preparada para a build anterior, **27294428 (1.0.7)**, e **não é compatível com a 1.0.8**.

A atualização muda os dados do jogo e os textos:
- 19 itens de Natal novos, com nome e descrição, quase todos paródias de filmes, livros e jogos;
- a habilidade de item Expecto Snowtronum;
- uma cena nova com Grgla e a carpa de Natal, e o inimigo Surpresa desagradável;
- dois comandos novos para trocar o herói de posição;
- a correção de uma frase repetida no inglês da entrada do mausoléu vermelho;
- sons e texturas novos e mudanças no executável, nas definições e nos níveis.

No total são 56 textos novos e 1 alterado. Nenhum texto foi removido e nenhum código de formatação mudou.

## Se você tem a Beta 4 instalada

A tradução instalada é uma cópia completa dos dados do jogo da versão 1.0.7, guardada em
`Documentos\Underkeep\mods\base`. O jogo carrega essa pasta no lugar dos arquivos originais. Depois da atualização,
ela pode esconder o conteúdo novo da 1.0.8, inclusive o evento de Natal, ou causar falhas. **Jogar a 1.0.8 com a Beta 4
instalada não foi testado.**

**Não jogue a 1.0.8 com a Beta 4 instalada.** O caminho mais simples é instalar a Beta 5 (seção abaixo): o instalador
dela oferece remover a Beta 4. Se preferir remover a Beta 4 antes, ou se não for instalar a Beta 5:

1. Feche o Underkeep.
2. Remova a tradução:
   - **Windows:** execute `Desinstalar-Underkeep-PTBR.exe`, da pasta extraída da Beta 4.
   - **Steam Deck:** no modo Desktop, abra `Instalador-Underkeep-PTBR.sh` e escolha **Desinstalar a tradução**.
3. Pronto: o jogo volta a usar só os arquivos originais da Steam, com todos os idiomas oficiais.

O desinstalador da Beta 4 continua funcionando depois da atualização do jogo. Ele confere que a pasta foi criada pela
tradução e que não foi modificada, e remove só essa pasta. Saves, configurações e outros mods não são tocados. Isso foi
conferido com o executável publicado da Beta 4 numa pasta Documentos de teste, com o jogo já na 1.0.8. Ainda não houve
teste numa instalação real.

Para conferir o estado, execute `Instalar-Underkeep-PTBR.exe --status` (Windows) ou escolha **Ver o estado** no
Steam Deck. Se o jogo mudou desde a instalação, aparece o aviso "O jogo mudou desde a instalação".

## Se você ainda não tinha instalado

O instalador da Beta 4 **recusa** a build 27473172 e não altera nada. A mensagem será "versão do jogo não suportada".
Isso é esperado: use a Beta 5.

## Beta 5 para o Underkeep 1.0.8

A **[v0.1.0-beta.5](https://github.com/rogrillo/underkeep-ptbr/releases/tag/v0.1.0-beta.5)** foi publicada em
21/12/2026, como *pre-release*, para a build 27473172:
- 5.857 de 5.857 textos traduzíveis identificados, inclusive os 56 do evento de Natal;
- o instalador reconhece só a build 27473172 e recusa as outras, inclusive a 1.0.7.

Os testes automatizados, de instalação e o CI foram aprovados. **O playtest no jogo ainda não foi feito**: relatos de
problemas são bem-vindos. O que foi e o que não foi validado está em [VALIDACAO_BETA5.md](VALIDACAO_BETA5.md).

1. Feche o jogo.
2. Baixe o ZIP da sua plataforma na página da release e confira o SHA-256.
3. Execute o instalador da Beta 5:
   - Windows: `Instalar-Underkeep-PTBR.exe`;
   - Steam Deck: `Instalador-Underkeep-PTBR.sh`.

   Se a Beta 4 ainda estiver instalada, o instalador pergunta "Desinstalar a versão anterior e instalar esta?". A
   remoção usa o registro da Beta 4 e apaga só a pasta que ela criou.
4. No jogo, escolha **Español** nas opções de idioma.

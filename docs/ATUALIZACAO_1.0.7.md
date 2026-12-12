# Underkeep 1.0.7 e a tradução PT-BR

Nota para quem usa a **Underkeep PT-BR v0.1.0-beta.3**.

> **A Beta 4, feita para o Underkeep 1.0.7, está em preparação e ainda não foi publicada.** Quando ela sair, estará
> em [Releases](https://github.com/rogrillo/underkeep-ptbr/releases). Até lá, jogue a 1.0.7 sem a tradução.

## O que aconteceu

O Underkeep recebeu a atualização **1.0.7**, build Steam **27294428**. A Beta 3 da tradução foi preparada para a build
anterior, **26770834 (1.0.6)**, e **não é compatível com a 1.0.7**.

A atualização muda os dados do jogo e os textos:
- nova troca de arma, com dica, comando e passo do tutorial;
- nova linha de dano adicional contra mortos-vivos nos itens;
- novo rótulo no mapa (Brenna);
- revisão do texto inglês em cerca de 500 falas e textos de interface;
- os cinco textos que a Beta 3 acrescentava ao espanhol (páginas 7 e 8 do "Como jogar" e Poção do esquecimento)
  agora existem no espanhol original.

## Se você tem a Beta 3 instalada

A tradução instalada é uma cópia completa dos dados do jogo da versão 1.0.6, guardada em
`Documentos\Underkeep\mods\base`. O jogo carrega essa pasta no lugar dos arquivos originais. Depois da atualização,
ela pode esconder o conteúdo novo da 1.0.7 ou causar falhas. **Jogar a 1.0.7 com a Beta 3 instalada não foi testado.**

**Desinstale a Beta 3 antes de jogar a versão 1.0.7:**

1. Feche o Underkeep.
2. Remova a tradução:
   - **Windows:** execute `Desinstalar-Underkeep-PTBR.exe`, da pasta extraída da Beta 3.
   - **Steam Deck:** no modo Desktop, abra `Instalador-Underkeep-PTBR.sh` e escolha **Desinstalar a tradução**.
3. Pronto: o jogo volta a usar só os arquivos originais da Steam, com todos os idiomas oficiais.

O desinstalador da Beta 3 continua funcionando depois da atualização do jogo. Ele confere que a pasta é a que ele
criou e que não foi modificada, e remove só essa pasta. Saves, configurações e outros mods não são tocados. Isso foi
conferido com o executável publicado da Beta 3 numa pasta Documentos de teste, com o jogo já na 1.0.7. Ainda não houve
teste numa instalação real.

Para conferir o estado, execute `Instalar-Underkeep-PTBR.exe --status` (Windows) ou escolha **Ver o estado** no
Steam Deck. Se o jogo mudou desde a instalação, aparece o aviso "O jogo mudou desde a instalação".

## Se você ainda não tinha instalado

O instalador da Beta 3 **recusa** a build 27294428 e não altera nada. A mensagem será "versão do jogo não suportada".
Isso é esperado: aguarde a Beta 4.

## Beta 4 para o Underkeep 1.0.7 (em preparação)

A **v0.1.0-beta.4** foi preparada para a build 27294428:
- 5.801 de 5.801 textos traduzíveis identificados;
- textos novos traduzidos e textos alterados pela revisão do inglês revisados;
- o instalador reconhece só a build 27294428 e recusa as outras, inclusive a 1.0.6.

Os testes automatizados e de instalação foram aprovados. **O playtest no jogo ainda não foi feito.** O que foi e o
que não foi validado está em [VALIDACAO_BETA4.md](VALIDACAO_BETA4.md).

Quando ela for publicada:
1. Feche o jogo.
2. Baixe o ZIP da sua plataforma na página da release e confira o SHA-256.
3. Execute o instalador da Beta 4:
   - Windows: `Instalar-Underkeep-PTBR.exe`;
   - Steam Deck: `Instalador-Underkeep-PTBR.sh`.

   Se a Beta 3 ainda estiver instalada, o instalador pergunta "Desinstalar a versão anterior e instalar esta?". A
   remoção usa o registro da Beta 3 e apaga só a pasta que ela criou.
4. No jogo, escolha **Español** nas opções de idioma.

---
description: "Quality of Life (QoL) no Days of Britannia: Health Bar Collectors, Auto Reconnect, Treasure Map Book, Arsenal, Baú de Recursos e ressurreição inteligente."
---

# Quality of Life (QoL)

O que o DoB faz para você passar mais tempo jogando e menos tempo arrumando
barra, mapa, mochila e equipamento.

## Health Bar Collectors { #health-bar-collectors }

Caixas na tela que juntam sozinhas as barras de vida. Elas só mostram: **não
atacam nem escolhem alvo**.

<figure class="dob-figure"><img src="/assets/wiki/qol/collectors.webp?v=20270101" alt="Seis barras de vida numeradas à esquerda e seis monstros com círculo da mesma cor e do mesmo número" width="1070" height="649" loading="lazy"><figcaption>Cada monstro tem o número e a cor da barra dele. O anel branco marca quem você está atacando.</figcaption></figure>

**Para ligar:** digite `-collectors on`, ou marque `Enable Health Bar Collectors`
em `Options > General`. Personagem novo já começa com a caixa de monstros ligada.

- **Party & Pets:** grupo, aliados de guild e os pets deles.
- **PvM Enemies:** monstros hostis a até **18** tiles, até **12** barras, conforme o tamanho da caixa. Quem está atacando você tem preferência. Quem morre ou se afasta sai da caixa.
- **Não entram sozinhos:** outros jogadores, pets dos outros e criaturas cinza. Essas barras você puxa com a mão.
- **Numerar os monstros:** digite `-collectors numbers`, ou marque `Number monsters and their bars`.
- **Mudar de lugar e de tamanho:** digite `-collectors edit`, arraste a caixa e puxe o canto. `Cfg` abre as opções, e `Done` termina.

## Auto Reconnect { #auto-reconnect }

O servidor reiniciou ou a internet caiu? O jogo espera o servidor abrir e volta
sozinho para a mesma conta e o mesmo personagem.

<figure class="dob-figure"><img src="/assets/wiki/qol/reconnect-login.webp?v=20270101" alt="Tela de login com a opção AUTO RECONNECT marcada" width="640" height="480" loading="lazy"><figcaption>A opção fica na tela de login e vem desligada.</figcaption></figure>

- **Para ligar:** marque `AUTO RECONNECT` na tela de login.
- **Para parar:** clique em `CANCEL` no aviso de reconexão. Ele também para se a senha for recusada.
- **Com mais de uma conta aberta**, cada janela volta para o seu personagem.
- **O macro volta junto:** o [DoB Razor](../primeiros-passos/dob-razor.md) recomeça a macro em loop ou o script que estava rodando.

Deixe a janela do jogo aberta. Se o patch trouxer cliente novo, feche o jogo e
abra pelo launcher para atualizar.

## Treasure Map Book { #treasure-map-book }

Um livro só para todos os seus mapas do tesouro, do mapa fechado ao baú. O
Mapmaker vende por **250.000** de gold.

<figure class="dob-figure"><img src="/assets/wiki/qol/livro-lista.webp?v=20270101" alt="Livro de mapas aberto com mapas Trove, cada um com Ver, Bússola e Tirar ou com Decodificar, e o botão Cavar" width="752" height="520" loading="lazy"><figcaption>Cada mapa com Ver, Bússola e Tirar. Os que faltam decodificar ficam no fim, e Cavar está no pé da página.</figcaption></figure>

- **Guarda até 500 mapas.** Começa com **100**, passa a **250** por **350.000** de gold e a **500** por mais **650.000**.
- **Não pesa nada**, conta como **um** item na mochila e fica com você quando você morre.
- **Recolhe tudo de uma vez:** aponte o cursor do livro para a mochila ou outro container seu, e os mapas que você decodificou vão para ele.
- **Decodificar** ali mesmo, sem tirar o mapa do livro.
- **Índice** com a contagem por nível e por prazo, para você saber o que vence primeiro.
- **Ver** abre o mapa sem tirá-lo do livro, e **Bússola** liga uma seta que aponta para o baú.
- **Cavar** escava o mapa do livro mais próximo de você, sem cursor.
- **Nenhum mapa se perde no reset de 30 dias:** ele continua no livro e pode ser decodificado de novo.

<figure class="dob-figure"><img src="/assets/wiki/qol/livro-indice.webp?v=20270101" alt="Índice do livro com a contagem de mapas por nível e por prazo e o botão de expandir para 500" width="752" height="520" loading="lazy"><figcaption>O índice mostra o que vence primeiro e traz o botão para aumentar o livro.</figcaption></figure>

Os detalhes estão em [Mapas do Tesouro](mapas-tesouro.md).

## Arsenal da casa { #arsenal }

O **Armory** guarda o seu equipamento e os seus consumíveis, e veste você de novo
depois de uma morte. O Architect vende por **250.000** de gold, **1** por casa.

<figure class="dob-figure"><img src="/assets/wiki/qol/arsenal.webp?v=20270101" alt="Janela do Arsenal com cinco loadouts, as categorias, a busca e as armaduras guardadas" width="660" height="670" loading="lazy"><figcaption>Os 5 loadouts em cima, e os itens guardados embaixo, por categoria.</figcaption></figure>

- **5 loadouts**, divididos entre o dono e os co-donos. Cada um grava o tipo, o material e o tier das peças que você usa, e veste peças iguais que estiverem guardadas.
- **Joias com a Maestria certa:** o loadout escolhe a guardada de maior nível daquela Maestria PvM.
- **Busca** por nome ou por Maestria, e filtro por categoria.
- **Guarda** armas, armaduras, joias, roupas, poções, reagentes, flechas, bandagens, Scrolls of Knowledge comuns e Arcana Scrolls.

As regras completas estão em [Casas](casas.md).

## Baú de Recursos { #bau-de-recursos }

O **Resource Chest** guarda os recursos de craft da casa, e você fabrica usando
direto dele. O Architect vende por **500.000** de gold, **1** por casa, para o dono
e os co-donos.

<figure class="dob-figure"><img src="/assets/wiki/qol/bau.webp?v=20270101" alt="Janela do Baú de Recursos ao lado da janela de Blacksmithing, que mostra o ferro com +casa" width="1115" height="530" loading="lazy"><figcaption>Com o baú ligado, a janela de craft soma o que está nele.</figcaption></figure>

- **Craft direto do baú:** dentro da casa, todo craft usa primeiro a mochila e depois o baú, com Alchemy e Inscription incluídas. O dono liga isso na janela do baú. A janela de craft mostra o total com `+casa`.
- **Guardar:** aponte para você, para um container seu, para um container secured da casa ou para um item. Commodity deeds cheios também entram.
- **Retirar:** a quantidade que você quiser, solta ou já em commodity deed, sem precisar de um deed vazio.
- **Encher rápido:** o Alquimista e o Mago vendem deeds de **1.000** garrafas ou reagentes.

O que está nele conta no armazenamento da casa. Se o baú for retirado ou a casa
cair, os recursos vão para o banco em commodity deeds.

## Ressurreição inteligente { #ressurreicao-inteligente }

Levantou com bandagem ou Resurrection perto do corpo? O equipamento que ainda
estava nele volta a ser vestido, e o resto vai para a mochila.

<figure class="dob-figure"><img src="/assets/wiki/qol/ressurreicao.webp?v=20270101" alt="À esquerda, o fantasma ao lado do corpo e de uma curandeira; à direita, o personagem de pé e com a armadura vestida" width="960" height="540" loading="lazy"><figcaption>Antes e depois da bandagem: o personagem levanta já vestido.</figcaption></figure>

Veja [Morte e recuperação](../primeiros-passos/morte-recuperacao.md).

## E mais

- **Auto attack em PvM:** ataca sozinho a criatura hostil mais próxima. Veja [Caça PvM](caca-pvm.md).
- **Kit de reparo:** conserta o equipamento, a mochila ou tudo de uma vez, sem falhar.
- **Runic Atlas:** **48** runas e até **100** cargas num livro só, vendido pelo Mage.
- **Proteção de cursor:** o item na mão ao morrer ou deslogar vai para a mochila ou o banco, nunca para o chão.

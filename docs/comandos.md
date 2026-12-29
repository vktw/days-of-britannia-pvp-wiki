---
description: "Referência dos comandos do shard com sintaxe exata para arena, eventos, leilão, pets, rankings e busca."
---

# Comandos de jogador

## `.arena`

Abre o gump da arena para escolher combate contra outro jogador ou contra o PvP Trainer, selecionar o modo de loot quando aplicável e acompanhar ranking e temporada. NuJelm aceita somente Personal Loot.

## `.achievements`

Abre o catálogo de Achievements, acompanha o progresso e mostra as recompensas já liberadas. O primeiro login apresenta o sistema automaticamente e oferece a mesma entrada para quem quiser consultá-lo depois.

## `.patchnotes`

Abre as notas da versão mais recente dentro do jogo. O painel segue a
preferência de idioma do personagem e permite alternar entre português e inglês
enquanto permanece aberto.

## `.options`

Abre as preferências do personagem, incluindo o idioma **Português** ou
**English** para menus bilíngues. Quando uma tradução não existe, o sistema usa o
idioma disponível. A preferência também se aplica a Help, Patch Notes,
Achievements e Hunter's Compendium.

Desde o 3.1.0, a janela tem também as seções:

- **Conta:** vincule um e-mail (um código chega nele e você o digita na janela; um e-mail serve até três contas), troque o e-mail confirmando o novo com um código (vale em 24 horas, e o antigo recebe aviso) e use **Mudar senha**, com a senha atual e uma nova de pelo menos 8 caracteres.
- **PvP:** as preferências de PvP, também em português.
- **Guia:** desliga a seta dos primeiros passos; a mensagem com o próximo lugar continua.

## `.email` e `.senha` (`.password`)

Abrem as mesmas janelas de e-mail e de troca de senha da seção Conta do
`.options`.

!!! tip "Esqueceu a senha?"
    Na tela de login, digite sua conta e, no lugar da senha, `recuperar`. Uma
    senha nova chega no e-mail vinculado e vale por 24 horas; a antiga continua
    funcionando até você entrar com a nova. O launcher 1.6.0 também tem
    **Esqueci minha senha** e **Esqueci minha conta**.

## `.pvp`

Abre as preferências de PvP, na seção PvP do `.options`, para a barra colorida de cooldown de poções, que esvazia a cada segundo, e para as mensagens de aplicação de poison.

## `.skillcheck`

Separa o sucesso do teste e o ganho de skill, explica tentativas que não treinam
ou já estão saturadas e mostra o progresso protegido. Em crafts, também separa
o check interno real do resultado final da receita. Skills com 100.0 de valor
base são ignoradas; em Tailoring, ausência de uma rolagem de ganho é mostrada
como chance não aplicável, não como 0%.

## `.help`

Abre a ajuda do DoB com descrições curtas dos comandos e acesso direto às ações
disponíveis. A primeira página também mostra personagens online e o recorde
histórico, incluindo staff.

## `.store`

A Ultima Store está desativada. Não há compras, entregas ou uso de Sovereigns pela loja.

## `.dailydungeon`

Mostra qual Daily Dungeon está selecionada e quanto tempo falta para a próxima rotação. Desde o 0.53.0, a rotação acontece 1 vez por dia. Use o comando antes de sair para aproveitar os bônus de experiência de Maestria PvM e Loot Packs.

## `.events`

Abre o registro do **Free-for-All** semanal, a partir de 15 minutos antes do horário. No 2.5.0, a janela passou a listar os eventos do shard, cada um com seu botão: o do Free-for-All abre a inscrição, com volta à lista, e o do Hall of Echoes abre as reservas. Veja [Free-for-All](sistemas/free-for-all.md) e [Hall of Echoes](sistemas/hall-of-echoes.md).

## `.fortunetide`

Mostra o porto e o horário da **Fortune Tide** do dia, e diz se ela está ativa onde você está. Veja [Mapas do Tesouro](sistemas/mapas-tesouro.md).

## `.pets`

Mostra todos os seus seguidores (pets, invocações e mercenários), onde cada um está e quantos slots ocupa, e permite liberá-los mesmo de longe. Perto de você é a liberação normal; longe, o seguidor parte de vez. A montaria em uso e um animal de carga com itens não podem ser liberados. Veja [Pets e montarias](sistemas/pets-montarias.md).

## `.rankings`

Abre os rankings. A partir de janeiro de 2027, cada aba mostra o mês e tem um
botão para o global: Evento, XP PvM, Arena, Lux e Nox, Domesticação, Conquistas,
Gold, Caçadores, Procurados, Assassinatos e APKs. Personagens conectados,
inclusive staff, podem consultar o menu, mas contas de staff e contas excluídas
não aparecem nos resultados. A sua posição também é destacada. Veja [Rankings do
mês](sistemas/rankings.md).

## `.iceberg`

Durante a [Season of the Frozen Tide](sistemas/season-of-frozen-tide.md), em
janeiro, mostra o iceberg que está de pé e os próximos horários.

## `.auction`

Abre o **leilão global**: liste qualquer item negociável da mochila por **24**, **48** ou **72** horas, com lance inicial e incremento (até **10** leilões por conta). Com o banco aberto, também dá para leiloar itens dele, inclusive de dentro de uma bolsa. Commodity deeds preenchidas entram com a mercadoria dentro (vazias são recusadas). Veja [Leilão](sistemas/leilao.md) para comissões, prorrogação e anonimato.

!!! success "Status: 0.42.0"
    Os comandos abaixo estão disponíveis aos jogadores no servidor oficial.

---
description: "Leilão global com .auction: duração, lances, comissão e itens do banco."
---

# Leilão

O **leilão global** negocia itens entre jogadores com o comando **.auction**:
liste qualquer item negociável da mochila por **24**, **48** ou **72** horas,
com o lance inicial e o incremento que você escolher (até **10** leilões por
conta).

O lance sai do gold do banco e volta se for superado; um lance nos últimos
**5 minutos** estende o leilão em **5 minutos**. Ninguém vê quem vende nem
quem dá lance. Depois do primeiro lance o leilão não pode ser cancelado; a
venda paga o preço menos **10%** de comissão, e o item não vendido volta ao
seu banco.

Na janela, a imagem, o nome, o lance, o tempo e o botão de cada lote ficam
alinhados na mesma linha. Também dá para leiloar itens do banco: com o banco
aberto, use o comando e escolha o item direto dele, inclusive de dentro de
uma bolsa. Commodity deeds preenchidas também entram: a deed vai a leilão com
a mercadoria dentro (vazia é recusada). A janela ficou mais larga para caber
lances de até **100.000.000**.
Os lotes semanais do servidor estão [mais abaixo](#leiloes-do-servidor-toda-semana).

Os leilões têm canal próprio no Discord: cada leilão é anunciado ao abrir,
com novo aviso no máximo uma vez por hora quando recebe lances novos, e ao
terminar. Nenhum anúncio mostra quem vende ou dá lance.

## Leilões do servidor toda semana

O servidor também põe lotes no `.auction`. Desde o 3.5.0 são estes, todos por
**48 horas** e com lances subindo de **1.000**:

| Lote | Quando (Brasília) | Lance inicial |
|---|---|---:|
| Montaria Bloodfrost | Segunda a quarta, às 20:00 | 100.000 |
| Tinta de roupa exclusiva | Quarta a sexta, às 20:00 | 50.000 |
| Arma de Power | Toda semana | 20.000 |
| Escudo de Fortification | Toda semana | 20.000 |
| Arma de Vanquishing | Toda semana | 100.000 |
| Escudo de Invulnerability | Toda semana | 100.000 |

- **Bloodfrost** é uma cor que só existe no leilão. Quatro cavalos, uma lhama e três ostards se revezam. A montaria vem em estatueta, não procria e pode ser revendida.
- **As tintas** têm um uso e também só existem no leilão. As cores se revezam: **Sunset**, **Moonlight**, **Scarletwood** e **Frostberry**.

<figure class="dob-figure"><img src="/assets/wiki/leilao/bloodfrost.webp?v=20261229" alt="Oito montarias em vermelho-sangue e branco-gelo, entre cavalos, lhama e ostards" width="960" height="535" loading="lazy"><figcaption>As montarias Bloodfrost.</figcaption></figure>

<figure class="dob-figure"><img src="/assets/wiki/leilao/tintas.webp?v=20261229" alt="Robes e vestidos nas quatro tintas do leilão: Sunset, Moonlight, Scarletwood e Frostberry" width="960" height="607" loading="lazy"><figcaption>As quatro tintas em um robe e em um vestido.</figcaption></figure>

## Continue explorando

Consulte [Comandos](../comandos.md) para o `.auction` e [Kharag](kharag.md) para
as encomendas que terminam em leilão.

!!! success "Status: 3.5.0"
    Leilão global de itens entre jogadores.

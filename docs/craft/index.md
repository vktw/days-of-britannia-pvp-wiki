---
description: "Visão geral do craft: nove categorias, materiais, faixas de skill e chances oficiais do servidor."
---

# Craft

O catálogo atual organiza o craft em nove categorias. Esta seção reúne as
receitas de maior interesse para jogadores, os materiais exigidos, a faixa de
skill e um controle para consultar a chance-base de sucesso.

!!! success "Fonte oficial"
    As tabelas foram conferidas no catálogo oficial do servidor. O gump de craft
    dentro do jogo continua sendo a referência final para receitas nativas que
    não aparecem nesta seleção player-facing.

## Escolha uma categoria

- [Alchemy](alchemy.md): poções e ingredientes alquímicos.
- [Blacksmithy](blacksmithy.md): armas, armaduras, metais e ferramentas de forja.
- [Bowcraft](bowcraft.md): arcos, bestas, flechas e linhas DoB Weapons.
- [Carpentry](carpentry.md): armas de madeira, móveis e peças especiais.
- [Cartography](cartography.md): mapas, cartas e atlas.
- [Cooking](cooking.md): comida, receitas especiais e preparos que exigem calor.
- [Inscription](inscription.md): livros, scrolls e receitas de escriba.
- [Tailoring](tailoring.md): roupas, couro, quivers e belts.
- [Tinkering](tinkering.md): ferramentas, joias e DoB Tools.

Peças com visual próprio, que só faz quem aprendeu a receita, estão em
[Receitas especiais](receitas-especiais.md).

## Skill-base e chance de sucesso

| Categoria do menu | Skill-base usada na consulta | Observação |
|---|---|---|
| Blacksmithy | Blacksmith | Metais especiais têm curvas próprias. |
| Bowcraft | Fletching | A categoria pública é chamada Bowcraft. |
| Cartography | Cartography | O resultado depende do mapa escolhido. |
| Cooking | Cooking | Algumas receitas têm chance-base diferente. |
| Inscription | Inscribe | A chance de craft não altera o dano mágico. |
| Tailoring | Tailoring | Exceptional é uma rolagem separada. |
| Tinkering | Tinkering | DoB Tools usam curvas especiais. |

Para uma receita comum, o servidor parte da chance na skill mínima e avança até
100% na skill máxima. O controle usa a **skill base** informada pelo jogador e
não aplica bônus temporários de item, talisman, bancada ou ferramenta ativa. As
políticas especiais de DoB podem substituir essa curva linear.

Nesta prévia local, as tabelas e os controles estão deliberadamente limitados a
105.0 de skill. Quando a fonte oficial continua além desse ponto, a prévia não
extrapola a curva depois do corte.

## Peso dos recursos

Cada unidade de **Ingots** e **Boards** pesa **0,5 stone** no servidor atual;
**Hides** pesam **1,0 stone** e **Leather** pesa **0,5 stone** por unidade.
O material escolhido continua determinando a identidade e a cor dos itens nas
receitas que aceitam variação de recurso.

## Reposição de minérios e madeiras especiais

A reposição global por hora de minério e madeira especiais é multiplicada pelos
IPs únicos ativos, e o limite de estoque acompanha a população. A verificação
considera os IPs únicos dos jogadores conectados exibidos no painel de status;
créditos já acumulados são preservados após reinícios. O limite de entrega por
hora não muda.

## O que significa Exceptional

Chance de sucesso responde se o item será produzido. Exceptional é uma rolagem
de qualidade separada e só aparece quando a receita e a categoria permitem esse
resultado. Por isso, as páginas exibem essas informações em colunas distintas e
não somam os percentuais.

## Missões de ofício no 2.9.0

Edric agora também oferece **Tinkering, Fletching e Cartography**, totalizando
**13** ofícios. Nas missões, toda tentativa de craft que consome material conta,
inclusive receita fácil; a janela não corta mais tarefas longas. O título **the
Jack of All Trades** exige os 13 ofícios, e quem já o tinha não perde o título.

## Missões de ofício no 2.3.0

**Edric, o Instrutor de Ofícios**, fica ao lado do banco de Britain com missões
para **10** ofícios: Mineração, Ferraria, Lenhador, Carpintaria, Alfaiataria,
Pesca, Culinária, Alquimia, Inscrição e Doma. Ao aceitar, a skill sobe para
**30** e você ganha a ferramenta do ofício; ao cumprir a tarefa, a skill sobe
para **60** e você ganha uma ferramenta Enduring do ofício, um
[Tome of Expertise](../sistemas/tomes-expertise.md) e **500** de XP de Maestria
PvM. No 2.4.0, as missões de produção (Ferraria, Carpintaria, Alfaiataria,
Culinária, Alquimia e Inscrição) contam toda tentativa de fabricar, com ou sem
sucesso; a doma conta só sucessos; os totais não mudaram. Quem conclui todos os ofícios ganha mais **1.000** de ouro, **1.000** de
XP e o título the Jack of All Trades. Uma missão por vez, cada ofício uma vez
por personagem.

!!! info "Escopo da primeira organização"
    As páginas priorizam receitas especiais do DoB e referências práticas do
    catálogo nativo. Receitas não listadas continuam acessíveis no gump oficial;
    elas podem ser incorporadas gradualmente sem mudar os endereços desta seção.

!!! warning "Prévia local"
    Esta reorganização está na branch de trabalho para revisão visual. Nenhum
    commit, merge, push ou deploy acompanha esta prévia.

---
description: "Recompensas PvM: XP de Maestria, gold, Loot Packs, tintas e itens de caça elegível."
---

# Recompensas PvM

No PvM customizado do shard, derrotar uma [criatura elegível](../sistemas/caca-pvm.md) pode conceder experiência de Maestria PvM a participantes próximos com direito ao loot. Gold, chance de Loot Pack e outras recompensas acompanham a resistência do encontro; a classe de Threat ajuda a comparar o risco, mas não garante um item específico.

O gold PvM centralizado usa atualmente fator **1,9** em vez de 2,3. A alteração não muda as regras de XP, Loot Packs ou bônus de Newcomer.

## Loot Packs

Um Loot Pack personalizado entrega um item de uma destas categorias:

- equipamento clássico disponível para jogadores;
- joia mágica de atributos;
- amuleto mágico de skill;
- utilidades, como Bag of Sending ou Powder of Translocation.

No 3.2.0, uma utilidade rara pode ser o **Quiver of Infinity**, em vez de parte do Powder of Translocation. Ele comporta até **500** flechas ou bolts, reduz o peso da munição pela metade, pesa **1 stone**, não é blessed e ocupa o lugar da capa.

No 0.50.0, as utilidades incluem raramente **Academic Books**, o insumo da
Academic Bookcase de Carpentry. No 1.1.0 chegam o **Reinforced Cloth** (tecido
para roupas com o dobro de durabilidade, via Tailoring) e **máscaras** raras:
uma por dungeon da Daily (orc helm, urso, tribal com chifres, platemail mempo,
skull, ogre, cervo e tribal), com proteção de chain coif (mempo de plate
gorget), só Hardening, Fortification ou Invulnerability.

Criaturas mais resistentes oferecem mais oportunidades de Loot Pack. A seleção continua aleatória, e nem toda morte produz um pack ou Scroll of Knowledge.

Animais, criaturas atuais ou anteriormente domadas e summons não concedem gold,
XP ou loot de morte gerado pelo sistema.

## Tomes of Expertise

Criaturas PvM elegíveis, exceto animais, têm **7,5% de chance** de deixar um
Tome of Expertise. O item concede progresso permanente a uma das 49 skills;
craft e coleta ganham de **+1,0 a +5,0**, e as outras, de **+5,0 a +10,0**.
Consulte [Tomes of Expertise](../sistemas/tomes-expertise.md) para uso e
limites.

## Eyes of Newt

NPCs com **Magery acima de 50,0** podem carregar de 1 até `Magery/10` Eyes of
Newt no loot da morte e também podem fornecer o recurso ao serem esculpidos.
Nesse carving, Forensics faz o teste normal e acrescenta
`ceil((Forensics - 60) / 2)`% sem teto; o resultado é informado por uma mensagem
do sistema. O contrato especial entrega somente Eyes of Newt, sem liberar o
conjunto de recursos normais de carving.

## Carving de couro no 0.44.0

Criaturas elegíveis podem acrescentar **3–5 recursos de couro** ao cadáver.
**Forensic Evaluation** aumenta esse resultado em até **50% em 110.0**, com o
valor extra arredondado para cima. Uma lâmina comum, como **Kryss**, produz **Hides**; com
**Skinning Knife** ou **Butcher's War Cleaver** equipado, o resultado é
**Leather** cortado. A coleta ocorre uma vez por cadáver, e carvings especiais,
como **Eyes of Newt**, continuam preservados. A mensagem do carving informa o
percentual do bônus e os recursos extras.

## Loot Legendary ou superior no 0.45.0

Criaturas com qualidade **Legendary** ou superior podem deixar armas e armaduras
um tier acima: armas de Ruin a Vanquishing e armaduras de Defense a
Invulnerability. Shields e helms usam aparências permitidas de peças craftáveis,
sem alterar o Armor Rating. A **Chain Coif** mantém sua aparência própria.

## Great Harts no 0.46.0

Abater um Great Hart raro selvagem com direito ao loot concede exatamente uma
**tinta exclusiva** da variante e um **troféu de parede**, sem Gold, XP,
carving ou Loot Pack normal. Mortes sem participante elegível, pets, summons e
exemplares já domados não concedem essas recompensas. O XP de Maestria PvM da
caçada e da doma vem somente dos achievements; consulte
[Achievements](../sistemas/achievements.md) e [Spawns raros](../sistemas/spawns-raros.md).

No 0.49.0, as tintas especiais (Great Harts raros, Pestilent, Black Moon,
Heaven e Dragon Blood) também pintam o cabelo e a barba do próprio personagem
— mire em si mesmo — e a própria mochila. No 1.2.0, a mochila tingida ganha a
opção **Restore** no menu de contexto para voltar à cor original.

## Joias mágicas

Earrings, bracelets e rings mágicos podem aumentar STR, DEX ou INT enquanto estiverem equipados. As joias usam a aparência clássica de seu tipo e possuem durabilidade.

Golpes físicos podem desgastar uma das joias de atributos equipadas. Elas podem ser reparadas pelo fluxo normal de **Tinkering**, sujeito ao desgaste próprio de reparos repetidos.

## Joias da Arena e bônus de Maestria no 0.40.0

Na categoria **DoB Jewelry** de Tinkering, o 0.40.0 inclui somente três peças com os bônus fixos das joias da Arena:

- **Magic Earrings:** +5 INT.
- **Magic Ring:** +5 STR.
- **Magic Bracelet:** +5 DEX.

Novas joias mágicas vindas de Loot Packs podem receber um bônus de Maestria PvM entre **+1,00% e +7,50%**, em incrementos de **0,25%**. Ao equipar a peça, a Maestria correspondente fica ativa temporariamente e o Compendium exibe o bônus. Retirar a joia remove somente essa ativação temporária; ela não substitui os cinco espaços da build normal.

## Amuletos de skill

Amuletos podem elevar temporariamente uma skill disponível, inclusive acima de 100 de valor efetivo, sem alterar sua base permanente. Cada amuleto mostra seus usos restantes.

Uma ação relacionada à skill equipada consome um uso. O último uso ainda beneficia a ação e depois quebra o amuleto. Consultar propriedades, equipar ou guardar o item não consome cargas.

No 1.1.0, o amuleto de **Fishing** passa a gastar **1** uso a cada lance, inclusive na água rasa da costa e dos portos; o de **Item Identification** gasta **1** uso a cada Map in a Bottle aberto.

## Magic Skill Amulets no 0.42.0

## Amuletos de skill no 2.9.0

Os novos amuletos de Swordsmanship, Mace Fighting, Fencing, Archery, Wrestling,
Tactics, Anatomy, Parrying, Magery, Evaluating Intelligence, Resisting Spells,
Healing, Mining, Lumberjacking, Fishing e Musicianship têm **500–1.500** usos
no loot e **1.000–3.000** em tesouros. Cada ação da skill continua gastando um
uso; amuletos já existentes e as skills de crafting e restantes não mudam.

Os novos **Magic Skill Amulets** podem conceder bônus de **+1 a +5 em 80%**
das gerações e de **+6 a +10 em 20%**. A skill precisa estar ativa; skills
inativas e as oito skills modernas que começam em 100.0 não entram na rolagem.

O bônus pode levar a skill efetiva até **110.0**. As cargas, o consumo no uso
relacionado à skill e a quebra após o último uso seguem as regras dos amuletos
já descritas. No PvM, o bônus pode se combinar com o bônus próprio do Elven Bow
quando a skill correspondente for Archery ou Tactics.

## Amuletos de mais de uma skill no 3.3.0

Três amuletos servem a mais de uma skill, com bônus fixo. Cada teste de
qualquer uma das skills gasta um uso.

| Amuleto | Bônus | Usos | Onde |
|---|---|---:|---|
| Thief's Amulet | +5 em Stealing e Snooping | 300 | Silvo, por **500** Pontos de Ladino |
| Treasure Hunter's Amulet | +10 em Lockpicking e Remove Trap | 400 | Raro, nos baús Trove de mapa |
| Master Thief's Amulet | +10 em Stealing, Snooping, Hiding e Stealth | 500 | Raro, nos Trove do Cofre Selado |

## Transmog Potion no 3.3.0

A **Transmog Potion** dá a uma roupa ou peça de cabeça (elmo, chapéu ou máscara)
o visual e a cor de outra do mesmo tipo: robe com robe, capa com capa. A peça
mantém os próprios poderes e a durabilidade, e **a peça que dá o visual é
consumida**. Para voltar ao visual antigo, use outra poção com uma peça daquele
visual.

A poção pode cair das criaturas, com chance maior nos chefes, e o
[Kharag](../sistemas/kharag.md) vende por **600** pontos, em **Aparência**.

Desde o 3.4.0, a janela deixa escolher se a peça também ganha a cor da outra ou
mantém a própria, e as poções empilhadas podem ser separadas.

## Scroll garantido de bosses no 2.11.0

**Grummoth**, as quatro Lendas de Fire e Ice, o **Engine of Nightmares**, **Seris** e **Krampus** deixam um **Scroll of Knowledge** garantido. O scroll pertence ao grupo de Slayer do boss e revela a Maestria Lendária do grupo em **2%** dos casos.

## Newcomer

Personagens com o benefício Young elegível recebem **100% adicionais de
experiência de Maestria PvM** e **50% adicionais de gold de criaturas**. As regras
normais de participação, proximidade e direito ao loot continuam valendo.

Veja também [Maestria PvM](../sistemas/pvm-mastery.md) e [Threat Rating](../mundo/threat-rating.md).

!!! success "Status: 0.43.0"
    Criaturas elegíveis recompensam o grupo conforme a escala do encontro.

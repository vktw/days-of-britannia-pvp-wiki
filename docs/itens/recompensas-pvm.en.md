---
description: "PvM rewards: Mastery XP, gold, Loot Packs, dyes, and items from eligible hunts."
---

# PvM rewards

In the shard's custom PvM, defeating an [eligible creature](../sistemas/caca-pvm.md) may grant nearby participants with looting rights PvM Mastery experience. Gold, Loot Pack opportunities, and other rewards follow the encounter's resilience; the Threat class helps compare risk but does not guarantee a specific item.

Centralized PvM gold now uses a **1.9** factor instead of 2.3. This change does not alter XP, Loot Pack, or Newcomer bonus rules.

## Loot Packs

A custom Loot Pack delivers one item from one of these categories:

- classic equipment available to players;
- magical stat jewelry;
- magical skill amulets;
- utilities such as a Bag of Sending or Powder of Translocation.

In 3.2.0, a rare utility can be the **Quiver of Infinity**, instead of some Powder of Translocation. It holds up to **500** arrows or bolts, halves ammunition weight, weighs **1 stone**, is not blessed, and takes the cloak slot.

In 0.50.0, utilities rarely include **Academic Books**, the ingredient of the
Carpentry Academic Bookcase. In 1.1.0 come **Reinforced Cloth** (cloth for
double-durability garments, via Tailoring) and rare **masks**: one per Daily
dungeon (orc helm, bear, horned tribal, platemail mempo, skull, ogre, deer,
and tribal), with chain coif protection (mempo plate gorget), only Hardening,
Fortification, or Invulnerability.

More resilient creatures offer more Loot Pack opportunities. Selection remains random, and not every death produces a pack or Scroll of Knowledge.

Animals, currently or previously tamed creatures, and summons grant no gold,
XP, or system-generated death loot.

## Tomes of Expertise

Eligible PvM creatures, except animals, have a **7.5% chance** to drop a Tome
of Expertise. It grants permanent progress in one of the 49 skills;
crafting and gathering gain **+1.0 to +5.0**, the others **+5.0 to +10.0**. See
[Tomes of Expertise](../sistemas/tomes-expertise.md) for usage and limits.

## Eyes of Newt

NPCs with **Magery above 50.0** may carry 1 to `Magery/10` Eyes of Newt in death
loot and may also provide the resource when carved. For that carving, Forensics
uses the normal skill check and adds `ceil((Forensics - 60) / 2)`% with no cap;
the result is reported by a system message. The special contract delivers only
Eyes of Newt instead of the normal carving resource set.

## Leather carving in 0.44.0

Eligible creatures can add **3–5 base leather resources** to the corpse.
**Forensic Evaluation** increases this result by up to **50% at 110.0**, with
the extra amount rounded up. An ordinary blade such as a **Kryss** produces
**Hides**; with a **Skinning Knife** or equipped **Butcher's War Cleaver**, the
result is cut **Leather**. Collection happens once per corpse, and special
carvings such as **Eyes of Newt** remain available. The carving message reports
the bonus percentage and extra resources.

## Legendary or higher loot in 0.45.0

Creatures with **Legendary** quality or higher can drop weapons and armor one
tier above: weapons from Ruin through Vanquishing and armor from Defense through
Invulnerability. Shields and helms use permitted craftable appearances without
changing Armor Rating. **Chain Coif** keeps its own appearance.

## Great Harts in 0.46.0

Slaying a wild rare Great Hart with looting rights awards exactly one exclusive
variant **dye** and one **wall trophy**, with no Gold, XP, carving, or normal
Loot Pack. Deaths without an eligible participant, pets, summons, and already
tamed specimens grant none of these rewards. Hunt and tame PvM Mastery XP comes
only from the achievements; see [Achievements](../sistemas/achievements.md) and
[Rare spawns](../sistemas/spawns-raros.md).

In 0.49.0, special dyes (rare Great Harts, Pestilent, Black Moon, Heaven, and
Dragon Blood) also dye your own hair and beard — target yourself — and your
own backpack. In 1.2.0, the dyed backpack gains a **Restore** context-menu
option to return to the original color.

## Magical jewelry

Magical earrings, bracelets, and rings can increase STR, DEX, or INT while equipped. Jewelry uses the classic appearance of its item type and has durability.

Physical hits can wear down one equipped stat jewel. These jewels can be repaired through normal **Tinkering**, subject to the usual weakening from repeated repairs.

## Arena jewelry and Mastery bonuses in 0.40.0

In Tinkering's **DoB Jewelry** category, 0.40.0 includes only three pieces with the fixed Arena jewelry bonuses:

- **Magic Earrings:** +5 INT.
- **Magic Ring:** +5 STR.
- **Magic Bracelet:** +5 DEX.

New magical jewelry from Loot Packs can receive a PvM Mastery bonus from **+1.00% to +7.50%**, in **0.25%** increments. Equipping the piece temporarily activates the matching Mastery, and the Compendium displays the bonus. Removing the jewelry removes only that temporary activation; it does not replace the normal five build slots.

## Skill amulets

Amulets can temporarily raise an available skill, including above 100 effective value, without changing its permanent base. Each amulet displays its remaining uses.

An action related to the equipped skill consumes one use. The final use still
benefits the action and then breaks the amulet. Inspecting properties, equipping, or storing it does not consume
charges.

In 1.1.0, the **Fishing** amulet spends **1** use per cast, including in shallow coastal and port water; the **Item Identification** amulet spends **1** use per opened Map in a Bottle.

## Magic Skill Amulets in 0.42.0

## Skill amulets in 2.9.0

New amulets of Swordsmanship, Mace Fighting, Fencing, Archery, Wrestling,
Tactics, Anatomy, Parrying, Magery, Evaluating Intelligence, Resisting Spells,
Healing, Mining, Lumberjacking, Fishing, and Musicianship have **500–1,500** uses
from loot and **1,000–3,000** from treasure. Each skill action still spends one
use; existing amulets and crafting and remaining skills are unchanged.

New **Magic Skill Amulets** can grant **+1 to +5 in 80%** of generations and
**+6 to +10 in 20%**. The skill must be active; inactive skills and the eight
modern skills that start at 100.0 are excluded.

The bonus can raise effective skill to **110.0**. Charges, consumption on a
skill-related action, and breaking after the final use follow the amulet rules
above. In PvM, the bonus can combine with the Elven Bow's intrinsic bonus when
the matching skill is Archery or Tactics.

## Amulets of more than one skill in 3.3.0

Three amulets serve more than one skill, with a fixed bonus. Each check of any
of the skills spends one use.

| Amulet | Bonus | Uses | Where |
|---|---|---:|---|
| Thief's Amulet | +5 Stealing and Snooping | 300 | Silvo, for **500** Rogue's Points |
| Treasure Hunter's Amulet | +10 Lockpicking and Remove Trap | 400 | Rare, in Trove chests dug from maps |
| Master Thief's Amulet | +10 Stealing, Snooping, Hiding and Stealth | 500 | Rare, in the Sealed Vault's Troves |

## Transmog Potion in 3.3.0

The **Transmog Potion** gives a piece of clothing or a head piece (helmet, hat or
mask) the look and colour of another of the same slot: robe with robe, cloak
with cloak. The piece keeps its own powers and durability, and **the piece that
gives the look is consumed**. To get an old look back, use another potion with a
piece of that look.

The potion may drop from creatures, with a better chance from bosses, and
[Kharag](../sistemas/kharag.md) sells it for **600** points, under
**Appearance**.

Since 3.4.0, the window lets you choose whether the piece also takes the other's
color or keeps its own, and stacked potions can be split.

## Guaranteed boss scroll in 2.11.0

**Grummoth**, the four Fire and Ice Legends, the **Engine of Nightmares**, **Seris**, and **Krampus** leave a guaranteed **Scroll of Knowledge**. The scroll belongs to the boss's Slayer group and reveals that group's Legendary Mastery in **2%** of cases.

## Newcomer

Characters with the eligible Young benefit receive **100% additional PvM Mastery
experience** and **50% additional creature gold**. Normal participation, range,
and looting-right rules still apply.

See also [PvM Mastery](../sistemas/pvm-mastery.md) and [Threat Rating](../mundo/threat-rating.md).

!!! success "Status: 0.43.0"
    Eligible creatures reward the group according to the scale of the encounter.

---
description: "PvM hunting contracts, randomized objectives, and a wooden-crate reward."
---

# PvM hunting

PvM hunting contracts provide a guided activity for players who want to advance
through creature encounters and Mastery progression.

## What an eligible creature is

It is a **wild** creature that gives PvM rewards: Mastery XP, gold, Loot Packs,
Tomes, scrolls and progress in contracts and achievements. Almost every monster
in the world and in the dungeons counts.

**These do not count:**

- **Animals**, such as horses, deer, bears, wolves and alligators, even when they show Threat.
- **Pets** and any creature that **was ever tamed**, even once released.
- **Summoned creatures**, whether yours or another creature's.
- Creatures killed by the **guards**.
- Vendors, the PvP Trainer and some event creatures that are only helpers.

**You also need to:**

- have dealt enough damage to have looting rights;
- be **alive**, connected and within **18 tiles** of the creature when it dies;
- not be in an Arena fight.

To find out on the spot, kill one: if **You gain ... PvM Mastery XP** appears, it is
eligible. For a contract, it must also belong to the requested Slayer group, which
the tooltip shows.

## Where to find them

Two Hunters stand near the **Britain** and **Cove** banks in Felucca. Speak with
either one to review the available contract.

## How it works

- The contract presents a randomized hunting objective.
- Progress follows eligible PvM kills from the group named by the contract.
- While the contract is incomplete, target-group creatures grant **75%
  additional PvM Mastery XP**. This stacks with Young and Daily Dungeon and also
  applies to the kill that completes the objective.
- After completing the objective, deliver the contract to either Hunter.
- The reward is a **wooden crate** containing one PvM Loot Pack roll. Since 3.3.0, delivery also pays **100** [Kharag](kharag.md) points and **2,500** gold straight to the bank.

The contract uses eligible PvM Mastery XP progression as its reference and does
not create a parallel creature-loot table. Wild creature tooltips show the
Slayer Group, the same one used by Masteries, contracts, and scrolls. In 2.5.0,
Corpser, Reaper, Whipping Vine, Swamp Tentacle, Bogling, Bog Thing, and
Quagmire joined the Fey group. In 3.3.0, the Headless One joined the Humanoid
group.

Since 3.4.0, common creatures of the wild and the dungeons give more gold and
loot the longer they live: **+5%** an hour, up to **+250%**. The bonus shows under
the Threat, in cyan, and the oldest ones glimmer.

## Magical creatures

In the Erlking's Wild Hunt, he and his spectral hounds belong to the **Fey**
slayer group. Each hound defeated gives **5 Moonmarks** to participants, up to
**6 hounds** per hunt.

Striking your own pet or summon does not apply the **2-minute** combat lock;
striking another player's pet still counts as combat.

In PvM, magical creatures consider the actual success chance of **Cure** when
deciding whether to use it and may cast **Mana Drain** or **Mana Vampire**.
Protections for players, pets, and summons remain active; this behavior also
does not apply to the Arena or PvP.

Animals, currently or previously tamed creatures, and summons do not generate
normal PvM rewards.

Wild Hell Hounds count toward **Abyss** Hunts and Masteries and grant normal
rewards. Summoned, tamed, and formerly tamed versions remain rewardless.
Creatures explicitly marked as rewardless, including reinforcements summoned by
monsters, grant no XP, loot, or PvM progress.

Ensorcelled Armor belongs to **Abyss**. Eligible draconic variants count toward
**Reptilian** and **Dragon Slaying**.

## Burst protection

In eligible PvM, burst protection limits damage to **90 HP per hit** and **90 HP
total** within a **2.5-second** rolling window. This protection is specific to
PvM encounters and does not change PvP, Arena, or other damage sources.

## Orc Warlord in the Orc Cave

The Orc Cave holds the **Orc Warlord**, an orc commander with an Ogre Lord's
strength (STR 767–945, damage 20–25, 580–635 hits) and an orc's agility (DEX
91–115). It cannot be tamed.

The Warlord is the first to use a new melee combat mind, still in testing and
limited to new creatures: it chases at a horse's speed whoever attacks from
range, avoids magic fields, breaks free of paralysis, smashes Wall of Stone
and Energy Field, sniffs out whoever hides, goes after whoever heals its foes,
and calls other orcs to the fight. Creatures with this mind are worth more
Threat, with more gold, XP, and loot. In 0.51.0, it resists chained Peacemaking
and Provocation.

## Automatic retarget in 3.1.0

In war mode, when your target dies and other creatures are still attacking you,
your character attacks the nearest of them by itself, up to **12** tiles away.
Only wild creatures that attacked you first: never players, pets or players'
summons. If the creature you are hitting runs out of your weapon's reach for
**3 seconds** while another one is hitting you within reach, your character
turns to that one. Spells stay manual, and outside war mode nothing changes.

## Auto attack in 3.5.0

In the client's **Options** menu, below the Health Bar Collectors, there is a PvM
auto attack choice. With it on, in war mode, you attack the nearest hostile
creature by yourself, up to **10** tiles away. If the target stays out of your
reach for **1 second**, the nearest one you can reach takes its place. It never
picks a player or a pet. It starts on for a character new to the client and off
for those who already play.

## Creatures' corpses in 3.5.0

The corpse's name shows, in brackets, how many items are still there for you. A
stack or a bag counts as one. Another player's share is left out while it is
theirs alone, and **(empty)** means there is nothing left.

<figure class="dob-figure"><img src="/assets/wiki/caca/corpos.webp?v=20261229" alt="Three orc corpses with the number of items left beside each name; after looting, one shows empty in Portuguese" width="1100" height="460" loading="lazy"><figcaption>Before and after looting: each name tells how many items are left for you.</figcaption></figure>

## Tips

See [PvM Mastery](pvm-mastery.md) for progression and [PvM rewards](../itens/recompensas-pvm.md)
for the Loot Pack. The introductory [Achievements](achievements.md) path
remains the best starting point for new characters.

!!! success "Status: 3.5.0"
    PvM hunting contracts match the behavior confirmed on the official server.

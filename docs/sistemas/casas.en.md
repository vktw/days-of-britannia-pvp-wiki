---
description: "Houses: protection, doors, Armory, and the shard's storage rules."
---

# Houses

## Private-house boundary

Authorized players inside private houses are protected from external hostile
actions and cannot attack across the house boundary. Public houses remain
unchanged.

## Visible content in private houses

House content can also display objects placed in a private house. This
visibility does not grant outside interaction: containers, maps, and other
non-structural objects remain protected from removal, use, or transfer by
players without access.

## Same-floor interactions

Structural floors do not block interactions on the same floor when they are
below the line of sight. Walls, doors, other floors, and access rules remain
protected.

## Co-owner actions in 0.45.0

Co-owners can open and release chests locked down or secured by the owner,
except when the chest's security is set to **Owner**. They can also use Moving
Crates, toggle teleporters and public/private status, customize or convert the
house, change its sign, and use addons and decorations.

Transferring or demolishing the house, changing its model, managing vendors or
the co-owner list, and accessing chests with **Owner** security remain
owner-only actions.

In 0.51.0, **wooden boxes** (and similar reward boxes) only go on the floor of
a house you own or co-own. Already placed boxes stay where they are.

## Magincia in 0.49.0

Placing a house in **Magincia** no longer crashes the server, but the attempt
stays refused: building houses in the town is not allowed.

## Floor items and line of sight in 2.1.0

In 2.1.0, items left on the house floor no longer decay over time, even when
not locked down. In return, they count toward the house's item limit (the
storage on its sign), with everything they hold; a full house takes nothing
more on its floor.

Inside houses, line of sight follows the real height: the walls and doors of
the floor above, steps, and railings no longer block the view of a chest on
the floor below; someone standing in an arch or on a threshold sees normally.
Use locked-down chests from any tile within reach in every house; a real wall
between you and the chest still blocks.

## Commodity Deed Box

Bankers sell the **Commodity Deed Box for 20,000 Gold**. To operate Commodity
Deeds, the box must be **secured inside a house**; keeping it in your backpack
is not enough.

## Resource Chest and Armor Kits in 2.10.1

With crafting turned on in the **Resource Chest**, the owner and co-owners can
craft from inside the house, using the backpack first and then the chest. Since
**2.10.1**, this also applies to the **Platemail Armor Kit**, **Chainmail Armor
Kit**, and **Leather Armor Kit**: the window adds the chest's resources with
**+house**, and consumption uses the backpack before the chest. With crafting
off, outside the house, or without owner/co-owner access, the chest is not used.

## House Armory in 2.4.0

The house **Armory** is an addon sold by the Architect for **250,000** gold:
**1** per house. The owner and co-owners share its storage and **5** loadouts.
It holds weapons, armor, jewelry, clothing, potions, reagents, arrows, bolts,
bandages, and empty bags. A loadout records the type, material, and tier of
the pieces, and after a death it wears matching pieces from the storage. In
2.5.0, a loadout also records the weapons, bows, and shields you carry in your
backpack, bags inside it included; equipping it brings matching stored pieces
back to the backpack, never again the ones you already carry. Storing yourself
or a container opens a list where you can unmark what you want to keep. Taking
out a stack (potions, reagents, arrows, bandages) opens a window that asks how
many, with the whole stack filled in. A search field with a Search button
filters items by name (case and accents do not matter), in the chosen category,
each with its own Take; an empty field and Search show everything again. It
does not work in combat (**30** seconds).

## Armory updates in 2.7.0

The Armory also stores ordinary Scrolls of Knowledge and empty bottles. Search
finds a piece by the PvM Mastery it carries, and a loadout preserves that Mastery
when choosing the highest-level piece, then stats and durability — record
your loadouts again for it to apply. The action pause is **0.5 seconds**. The
list shows, beside each jewel, its Mastery with the bonus in purple and its
stat bonuses smaller (an amulet shows its skill bonus), and search finds these
words too.

## Reagent deeds in 3.2.0

The Armory accepts **reagent commodity deeds**. Storing a filled deed adds its reagents to storage and spends the deed, as redeeming it in the bank does. Deeds for other resources and empty deeds remain refused.

## Arcana Scrolls in the Armory in 3.5.0

The Armory also stores **Arcana Scrolls**, under Other. Each one shows the name of
its Arcana and school, and the search finds it by either. Loadouts do not take
them.

## Bulletin Board in 3.3.0

The house **Bulletin Board** follows the access level chosen in its menu. On
**Anyone**, the default, whoever passes by can read it and leave a message, even
in a private house and with the board on the outer wall. Players banned from the
house never post.

## Krampus on Dagger Isle in 2.8.0

The area south of **Dagger Isle**'s mountain no longer takes houses or breeding
pens. The restriction covers the whole Krampus event area; a building whose
footprint touches it is refused too.

!!! success "Status: 0.45.0"
    Co-owner permissions match the production notes.

---
description: "Reference of shard commands with exact syntax for arena, events, auction, pets, rankings, and search."
---

# Player commands

## `.arena`

Open the arena gump to choose combat against another player or against the PvP Trainer, select the loot mode when applicable, and track ranking and season. NuJelm allows Personal Loot only.

## `.achievements`

Open the Achievements catalogue, track progress, and review unlocked rewards. The first login introduces the system automatically, and the same command remains available afterward.

## `.patchnotes`

Open the latest version notes within the game. The panel follows the character's
language preference and can switch between Portuguese and English while it
remains open.

## `.options`

Open character preferences, including **Português** or **English** for bilingual
menus. When a translation does not exist, the system uses the available
language. The preference also applies to Help, Patch Notes, Achievements, and
the Hunter's Compendium.

Since 3.1.0 the window also has these sections:

- **Account:** link an e-mail (a code comes to it and you type it in the window; one e-mail serves up to three accounts), change the e-mail by confirming the new one with a code (it takes effect in 24 hours, and the old one is told) and use **Change password**, with the current password and a new one of at least 8 characters.
- **PvP:** the PvP preferences, also in Portuguese.
- **Guide:** turns off the first steps' arrow; the message naming the next place stays.

## `.email` and `.senha` (`.password`)

Open the same e-mail and password windows as the Account section of
`.options`.

!!! tip "Forgot your password?"
    At the login screen, type your account and, as the password, `recover`. A
    new password comes to the linked e-mail and is valid for 24 hours; the old
    one keeps working until you log in with the new one. Launcher 1.6.0 also
    adds password and account recovery.

## `.pvp`

Open the PvP preferences, in the PvP section of `.options`, for the colored potion cooldown bar, which empties each second, and poison application messages.

## `.skillcheck`

Separates check success from skill gain, explains attempts that do not train or
are already saturated, and displays protected progress. For crafts, it also
separates the real internal check from the recipe's final result. Skills at
100.0 base are ignored; in Tailoring, the absence of a gain roll is shown as
unavailable rather than 0%.

## `.help`

Opens DoB help with short command descriptions and direct access to available
actions. Its first page also shows online characters and the all-time record,
including staff.

## `.store`

The Ultima Store is disabled. Purchases, deliveries, and store use of Sovereigns are unavailable.

## `.dailydungeon`

Shows the selected Daily Dungeon and the time remaining until the next rotation. Since 0.53.0, rotation happens 1 time a day. Use it before heading out to take advantage of the PvM Mastery experience and Loot Pack bonuses.

## `.events`

Opens registration for the weekly **Free-for-All**, from 15 minutes before the time. In 2.5.0, the window lists the shard's events, each with its own button: the Free-for-All's opens registration, with a way back to the list, and the Hall of Echoes' opens the bookings. See [Free-for-All](sistemas/free-for-all.md) and [Hall of Echoes](sistemas/hall-of-echoes.md).

## `.fortunetide`

Shows the port and time of the day's **Fortune Tide**, and tells whether it is active where you are. See [Treasure Maps](sistemas/mapas-tesouro.md).

## `.pets`

Lists all your followers (pets, summons, and hirelings), where each one is and how many slots it takes, and lets you release them even from afar. Near you it is the usual release; far away, the follower leaves for good. The mount you ride and a pack animal carrying items cannot be released. See [Pets and mounts](sistemas/pets-montarias.md).

## `.rankings`

Opens the rankings. From January 2027 on, each tab shows the month and has a button
for the all-time board: Event, PvM XP, Arena, Lux and Nox, Taming, Achievements,
Gold, Manhunters, Most Wanted, Murders and Anti-PKs. Connected characters,
including staff, can browse the menu, but staff and excluded accounts do not
appear in the results. Your own position is highlighted too. See [Monthly
rankings](sistemas/rankings.md).

## `.iceberg`

During the [Season of the Frozen Tide](sistemas/season-of-frozen-tide.md), in
January, shows the iceberg standing and the next hours.

## `.auction`

Opens the global **auction**: list any tradeable item from your backpack for **24**, **48**, or **72** hours, with a starting price and increment (up to **10** auctions per account). With the bank open, you can also auction items from it, even from inside a bag. Filled commodity deeds go up with the goods inside (empty ones are refused). See [Auction](sistemas/leilao.md) for commission, extension, and anonymity.

!!! success "Status: 0.42.0"
    The commands below are available to players on the official server.

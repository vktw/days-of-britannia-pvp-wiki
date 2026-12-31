---
description: "Craft overview: nine categories, materials, skill ranges, and the server's official chances."
---

# Craft

The current catalog organizes crafting into nine categories. This section gathers
the recipes most useful to players, required materials, skill ranges, and a
control for checking base success chance.

!!! success "Official source"
    The tables were checked against the server's official catalog. The in-game
    craft gump remains the final reference for native recipes that are not part
    of this player-facing selection.

## Choose a category

- [Alchemy](alchemy.md): potions and alchemical ingredients.
- [Blacksmithy](blacksmithy.md): weapons, armor, metals, and forge tools.
- [Bowcraft](bowcraft.md): bows, crossbows, arrows, and DoB Weapons lines.
- [Carpentry](carpentry.md): wooden weapons, furniture, and special pieces.
- [Cartography](cartography.md): maps, charts, and atlases.
- [Cooking](cooking.md): food, special recipes, and preparations requiring heat.
- [Inscription](inscription.md): books, scrolls, and scribe recipes.
- [Tailoring](tailoring.md): clothing, leather, quivers, and belts.
- [Tinkering](tinkering.md): tools, jewelry, and DoB Tools.

Pieces with a look of their own, made only by those who learned the recipe, are in
[Special recipes](receitas-especiais.md).

## Base skill and success chance

| Menu category | Base skill used for the query | Note |
|---|---|---|
| Blacksmithy | Blacksmith | Special metals have their own curves. |
| Bowcraft | Fletching | The public category is called Bowcraft. |
| Cartography | Cartography | The result depends on the selected map. |
| Cooking | Cooking | Some recipes have a different base chance. |
| Inscription | Inscribe | Craft chance does not change magic damage. |
| Tailoring | Tailoring | Exceptional is a separate roll. |
| Tinkering | Tinkering | DoB Tools use special curves. |

For a regular recipe, the server starts at the chance for the minimum skill and
progresses to 100% at the maximum skill. The control uses the player's entered
**base skill** and does not apply temporary item, talisman, bench, or active-tool
bonuses. DoB special policies can replace the linear curve.

In this local preview, tables and controls are deliberately limited to 105.0
skill. When the official source continues beyond that point, the preview does
not extrapolate the curve past the cutoff.

## Resource weight

Each **Ingot** and **Board** currently weighs **0.5 stone**; **Hides**
weigh **1.0 stone** and **Leather** weighs **0.5 stone** per unit. The
selected material continues to determine item identity and color in recipes
that accept resource variants.

## Special ore and wood replenishment

Global hourly replenishment of special ore and wood is multiplied by unique
active IPs, and the stock cap follows population. The population check considers
the unique IPs of connected players shown in the status panel; accumulated
credit is preserved across restarts. The hourly delivery limit is unchanged.

## What Exceptional means

Success chance answers whether the item is produced. Exceptional is a separate
quality roll and appears only when the recipe and category allow it. For that
reason, the pages show the information in separate columns and do not add the
percentages together.

## Trade quests in 2.9.0

Edric now also offers **Tinkering, Fletching, and Cartography**, for **13**
trades total. Every craft attempt that consumes materials counts, including an
easy recipe; long tasks are no longer cut off in the window. The **Jack of All
Trades** title requires all 13 trades, and players who already had it keep it.

## Trade quests in 2.3.0

**Edric, the Trade Instructor**, stands beside the Britain bank with quests for
**10** trades: Mining, Blacksmithing, Lumberjacking, Carpentry, Tailoring,
Fishing, Cooking, Alchemy, Inscription, and Animal Taming. Accepting raises the
skill to **30** and gives the trade's tool; doing the task raises it to **60**
and gives an Enduring tool of the trade, a
[Tome of Expertise](../sistemas/tomes-expertise.md), and **500** PvM Mastery
XP. In 2.4.0, the crafting quests (Blacksmithing, Carpentry, Tailoring,
Cooking, Alchemy, and Inscription) count every craft attempt, successful or
not; taming counts only successes; the totals are unchanged. Finishing every
trade adds **1,000** gold, **1,000** XP, and the title the Jack of All Trades.
One quest at a time, each trade once per character.

!!! info "First organization scope"
    The pages prioritize DoB special recipes and practical references from the
    native catalog. Unlisted recipes remain available in the official gump and
    can be added gradually without changing this section's URLs.

!!! warning "Local preview"
    This reorganization is on the work branch for visual review. No commit,
    merge, push, or deploy accompanies this preview.

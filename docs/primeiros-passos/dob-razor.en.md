---
description: "DoB Razor: the assistant shipped with the official launcher, how it starts, and what it does."
---

# DoB Razor

The official launcher automatically launches **DoB Razor** together with the client. There is no need to open the wizard manually.

DoB Razor is a standalone release based on Razor CE 1.10.85.0. The current version is `1.10.85.0-dob.13`, which the launcher installs for everyone. Everything on this page is in it, except the **dob.21** section, which is only on the beta channel.

## Reusable functions

```text
def anunciar item quantidade
    sysmsg 'Item:' item
    sysmsg 'Quantidade:' quantidade
enddef

call anunciar 'Bandage' 50
```

- `def` and `enddef` delimit the function and its local parameters.
- `call` performs the function; the number of arguments must correspond to the declared parameters.
- `return` ends the current function without producing a value.
- Functions can call each other, with a limit of 32 simultaneous calls.

Statements can appear before or after the call. Each execution keeps its parameters in a local scope, including in nested calls.

### Example with routes and parameters

```text
def ir_para x y
    walkto x y any 1 run
enddef

call ir_para 2574 478
```

Parameters exist only inside the function. A function runs only through
`call`; `return` immediately ends the current function.

## Automatic routes

### `walkto`

Calculates a route through Razor pathfinding:

```text
walkto X Y [Z or any] [distance] [run]
```

- `X` and `Y` identify the destination.
- `Z` requires the exact level; `any` ignores height and uses only `X` and `Y`.
- `distance` defines how many tiles away still count as arrival.
- `run` requests running movement in ClassicUO.

```text
walkto 2558 504 0 1 run
walkto 2548 501 any 1 run
```

`walk` sends only one directional step, such as `walk 'North'`. `walkto`
calculates a complete route around obstacles known to the client. Use several
`walkto` waypoints for bridges, ramps, rivers, or elevation changes.

### `walkstop`

Cancels an active `walkto` route:

```text
walkstop
```

## Coordinates and Boolean loops

The `x`, `y`, and `z` expressions return the character's current ClassicUO
position and can be used in `if` and `while`:

```text
if y > 499
    sysmsg 'The character left the mining area.'
    walkto 2574 478 any 1 run
endif
```

`while true` repeats until `break`, `return`, or `stop`. `while false`,
`not true`, and `not false` are also accepted.

```text
while true
    say 'Running macro'
    wait 1000
endwhile
```

## Items, containers and logging

### `findtypein`

Searches for an item type only inside the specified container:

```text
findtypein container graphic [hue] [recursive]
```

When it finds an item, it returns `true` and saves the serial to the `found`
alias. `hue -1` accepts any color; `recursive true` includes nested containers.

```text
if findtypein resource_chest 0x1BF2 0 true
    sysmsg "Found ingots"
endif
```

### `counttypein`

Counts the total amount of an item in the specified container, adding stacks:

```text
counttypein container graphic [hue] [recursive]
```

```text
if counttypein backpack 0x1BF2 0 true < 100
    sysmsg "I have fewer than 100 ingots"
endif
```

### `moveitem`

Transfers an item through a controlled operation:

```text
moveitem item destination [amount] [timeout]
```

```text
if findtypein resource_chest 0x1BF2 0 true
    moveitem found backpack 100 30000
endif
```

The command waits for the shared queue, performs one `lift` followed by one
`drop`, waits for the cursor to clear, and applies a 150 ms interval before the
script continues. It does not interfere with Dress, Restock, or Organizer.

### `log`

Appends a timestamped line to a text file under `Scripts\Logs`:

```text
log "file.txt" "message" [other values]

log "blacksmith.txt" "Ingots:" counttypein backpack 0x1BF2 0 true
```

Only `.txt` files are accepted. Absolute paths, `..\`, and writes outside
`Scripts\Logs` are blocked; existing file content is not erased.

### Safety limits

- `findtypein` and `counttypein` do not search the ground, corpses, or world.
- External containers must be open, known, and nearby.
- `moveitem` does not allow autoloot, corpses, loose ground items, or direct
  transfers between two external containers.
- At least one side of the transfer must belong to the player.
- The update does not replace player logins, passwords, profiles, scripts,
  macros, hotkeys, or settings.

## Arcana in hotkeys, macros and scripts

The **32** [Arcana](../sistemas/arcana.md) spells work in Razor like any other:

- **Hotkey:** they are under `Hot Keys > Spells > Arcana`.
- **Macro:** when you record, the spell goes into the macro and is cast again on playback.
- **Script:** use the spell's name.

```text
cast 'Pluvia Ignea'
```

## Resuming after a disconnect

If the connection drops, Razor can resume by itself the looping macro or the script
that was running. The option is `Resume macro/script after disconnect`, in
`Macros > Options`, and it is on by default.

When the same character is back, Razor says so, waits **10** seconds and starts again
**from the beginning**. It does not start again if:

- you logged out on purpose or closed the client;
- the macro was not looping, or was already stopped or paused;
- the character is dead when the notice ends;
- you walked, pressed the stop hotkey or started something else during the notice.

## Compatibility and diagnostics

Scripts that don't use the new functions should continue to work as before. In the project's published tests, commands such as `wait` and `target`, in addition to pausing and canceling, preserve their normal behavior within functions.

Errors continue to indicate the original lines in the editor, making it easier to find missing functions, incorrect arguments, incomplete definitions, and excessively deep calls.

## New in dob.21, on the beta channel

!!! warning "Only for those on the beta channel"
    **dob.21** is optional and is only on the launcher's beta channel. Those on the
    stable channel use **dob.13** and do **not have** anything in this section yet.

**To try it:** in the launcher, open **Configurações** (Settings), go to **Canal de
atualizações** (Update channel) and join the beta. The launcher offers one optional
update at a time; if another shows up before Razor, install it and come back. **To
undo it:** **Configurações** and **Restaurar versão anterior** (Restore previous version).

### A spell and its target in one line

```text
cast 'spell' target
```

Razor answers the cursor as soon as it opens. The target can be `'self'`,
`'lasttarget'`, a serial or a variable.

```text
cast 'Heal' 'self'

if lasttargetexists
    cast 'Harm' 'lasttarget'
endif
```

- **Do not use** `waitfortarget` or `target` after it: the cursor was already answered.
- Before the spell, Razor closes any open cursor and clears the target queue. Your last target does not change.
- A harmful spell on `'lasttarget'` never goes to you, a friend, your party or someone off screen. With a serial or a variable, the choice is yours: it is only held back when the target is off screen.
- If the target does not exist, the spell is not cast and Razor says so. That is the case of `cast 'Heal' 'friend'` without the variable `friend`.
- If the server refuses the spell, for lack of mana, for example, the target is forgotten.
- With two spells almost together, the last one's target counts.
- `cast 'Heal'` alone still opens the cursor.

### `lasttargetexists`

It is true when the last target is a creature or a player on screen, and is not you,
a friend or someone in your party. Friends are those in the enabled groups of the
`Friends` tab. With Smart Targeting, the last harmful target counts.

```text
if lasttargetexists
    attack 'lasttarget'
endif
```

### `property` and `waitforprops`

They read numbers from an item's tooltip:

```text
waitforprops serial [timeout]
property 'name' serial
```

| Name | What it returns |
|---|---|
| `weight` | The item's weight: the whole pile, or the container with its contents |
| `durability` | The current durability |
| `maxdurability` | The maximum durability |
| `charges` | The charges of tools, instruments and kegs |

`waitforprops` asks for the tooltip and waits for it, **2000** ms by default.
`property` returns **0** when it does not know the value, so check `> 0` first:

```text
if findtype 0x09CC backpack as fish
    waitforprops fish 2000
    if property 'weight' fish > 0 and property 'weight' fish < 150
        lift fish
        drop 'ground'
    endif
endif
```

`charges` does not read wands, arcane clothing, repair kits or poison on weapons.
`weight` alone is still the weight your character carries.

### Script fixes

- **Semicolon:** inside quotes, it no longer cuts the text, as in `say 'one; two'`. In a comment, it no longer stops the script. One caution: if a valid command follows the `;`, it runs, as in `# note; wait 500`.
- **`overhead 'text' color serial`:** it now shows over the creature, player or item. The color is required; use `0` for none.
- **`attack` with a serial:** no longer gives an error when you have not targeted anything since login.
- **`hotkey 'Set Last Target'`:** the English name works in any Razor language.
- **`script 'name'` on the first line:** it now runs the other script, as it already did on any other line.

### Script list

- **See the hotkeys:** turn on `Show hotkeys in the script list` in `Scripts > Options`, or right-click the list. It is off by default.
- **Rename a category:** right-click it and pick `Rename category`.
- **The hotkey is no longer lost** when you rename a script or category, or move a script. The new name also goes to the other profiles, the macros and the `script 'name'` calls. Close your other clients before renaming.
- **Right click:** in the script and macro lists, it picks the item under the mouse.
- **`Scripts\Logs`:** no longer shows as a category, and `Logs` is not accepted as a category name. The `log` command's files stay there.
- **`Set` and `Unset`:** after you set the hotkey of a script, macro or agent, Razor goes back to the tab you came from, with the same script selected and the text you had not saved yet. If the key is already in use and you answer `No`, it stays in `Hot Keys`.

### Other fixes

- The buttons that copy serial, id and color in the `>info` and `>sysmsgs` windows work again.
- Updates no longer erase the counters you created.

### Your older scripts

Scripts from dob.13 keep working. The only difference: a valid target, or a name in
quotes, written after the spell used to be ignored and is now the target. If the next
line answers the cursor with `waitfortarget` or `target`, nothing changes. The update
keeps profiles, macros, scripts and counters.

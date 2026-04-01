# ScapeTests

Comprehensive test suite for verifying ScapeAPI-AI game engine mechanics against real OSRS behavior. Each test is designed to be performed in OSRS with the ScapeTickTracker RuneLite plugin active, capturing tick-level data that serves as ground truth.

---

## Purpose

ScapeAPI-AI implements OSRS-style mechanics (combat formulas, skilling, movement, tick system, economy, etc.). This repository contains 500+ tests that:

1. Describe exact steps to perform in OSRS
2. Define what tick data ScapeTickTracker should capture
3. Specify expected behavior and values
4. Map each test to the equivalent ScapeAPI-AI command

The captured OSRS tick data becomes the ground truth dataset for validating that ScapeAPI-AI produces identical results.

---

## How To Use

### Step 1: Install ScapeTickTracker

Install the ScapeTickTracker RuneLite plugin. It records:

- Game tick numbers (0.6s intervals)
- Player coordinates (x, y, plane)
- Animation IDs and durations
- Hitsplat values (damage, type, source)
- XP drops (skill, amount, tick)
- Inventory changes (item ID, quantity, tick)
- Equipment changes (slot, item ID, tick)
- NPC interactions (ID, action, tick)
- Chat messages and timestamps
- Prayer activation/deactivation ticks
- Run energy values per tick
- Special attack energy values

### Step 2: Pick a Test File

Tests are organized by system (01 through 43). Each file is self-contained with prerequisites and step-by-step instructions.

### Step 3: Set Up in OSRS

Follow the Prerequisites section of the test file. Get the required stats, items, and travel to the specified location.

### Step 4: Run Tests

Follow each test's Steps section exactly. ScapeTickTracker records automatically.

### Step 5: Export Tick Data

Export the ScapeTickTracker session as JSON. Each session file contains all recorded events with tick timestamps.

### Step 6: Compare with ScapeAPI-AI

Run the equivalent ScapeAPI-AI commands listed in each test. Compare the output against the OSRS tick data:

```
# Example: compare a melee hit
# OSRS tick data shows: tick 4521, hitsplat 15, animation 390
# ScapeAPI-AI command:
attack goblin
# ScapeAPI-AI output should show: damage 0-15 range, correct animation, correct tick timing
```

---

## Test Naming Convention

Each test has a unique ID following this pattern:

```
TEST-[FILE_NUMBER][SEQUENTIAL]-[SHORT_NAME]
```

Examples:
- `TEST-0101` = File 01 (Tick System), Test 01
- `TEST-0315` = File 03 (Combat Melee), Test 15
- `TEST-2707` = File 27 (Terrain/World), Test 07

---

## Marking Tests as Passed/Failed

Use this status table in your own tracking:

| Status | Meaning |
|--------|---------|
| UNTESTED | Not yet performed in OSRS |
| CAPTURED | OSRS tick data recorded, not yet compared |
| PASS | ScapeAPI-AI output matches OSRS tick data within tolerance |
| FAIL | ScapeAPI-AI output deviates from OSRS tick data |
| BLOCKED | Cannot test due to missing requirements (stats, quests, items) |
| SKIP | Test not applicable to current ScapeAPI-AI version |

Create a `results/` directory (gitignored) and track results in a spreadsheet or JSON file:

```json
{
  "TEST-0101": { "status": "PASS", "osrs_session": "session_20260331_001.json", "notes": "" },
  "TEST-0102": { "status": "FAIL", "osrs_session": "session_20260331_001.json", "notes": "Off by 1 tick on action queue" }
}
```

---

## Tolerance Rules

Some values have acceptable variance:

| Metric | Tolerance | Notes |
|--------|-----------|-------|
| Tick timing | Exact match | Must be same tick count |
| Damage rolls | Range match | Damage is random 0 to max hit; verify max hit matches |
| XP amounts | Exact match | XP per action is deterministic |
| Coordinates | Exact match | Tile positions must match |
| Animation IDs | Exact match | Same animation must play |
| Success rates | Statistical | Run 100+ attempts, compare percentage within 5% |
| Drop rates | Statistical | Run 1000+ kills, compare percentage within margin |

---

## File Index

| File | System | Tests |
|------|--------|-------|
| 01-tick-system.md | Tick timing, action queuing, tick manipulation | 15 |
| 02-movement.md | Walking, running, pathing, obstacles, teleports | 15 |
| 03-combat-melee.md | Attack styles, accuracy, max hit, XP | 15 |
| 04-combat-ranged.md | Ranged attacks, ammo, distance | 12 |
| 05-combat-magic.md | Spells, rune consumption, splash | 12 |
| 06-combat-prayer.md | Prayer activation, drain, protection | 12 |
| 07-combat-special.md | Special attacks, energy, effects | 12 |
| 08-combat-formulas.md | Accuracy rolls, max hit calcs, defence | 15 |
| 09-hitpoints.md | Damage, healing, death, respawn | 12 |
| 10-skills-gathering.md | Mining, fishing, woodcutting, farming, hunter | 15 |
| 11-skills-processing.md | Cooking, firemaking, smelting, runecrafting | 12 |
| 12-skills-combining.md | Herblore, crafting, fletching, smithing | 12 |
| 13-skills-activity.md | Agility, thieving, construction | 12 |
| 14-xp-system.md | XP rates, level thresholds, XP drops | 10 |
| 15-inventory.md | Pickup, drop, stack, weight, noted items | 12 |
| 16-equipment.md | Equip/unequip, stat bonuses, requirements | 12 |
| 17-banking.md | Deposit, withdraw, tabs, placeholders | 10 |
| 18-shops.md | Buy, sell, stock, pricing, restock | 10 |
| 19-grand-exchange.md | Buy/sell offers, price matching, tax | 10 |
| 20-npcs.md | Spawning, wandering, dialogue, services | 10 |
| 21-monsters.md | Aggro, drop tables, respawn, combat levels | 15 |
| 22-bosses.md | Mechanics, phases, unique drops, KC | 12 |
| 23-quests.md | Steps, requirements, rewards, quest points | 10 |
| 24-slayer.md | Task assignment, streaks, points, rewards | 12 |
| 25-food-potions.md | Eating delay, healing, potion effects | 12 |
| 26-death-mechanics.md | Grave, item loss, death costs, HCIM | 10 |
| 27-terrain-world.md | Tiles, chunks, elevation, water, boundaries | 10 |
| 28-buildings.md | Walls, doors, windows, clipping, rooms | 10 |
| 29-transportation.md | Teleports, fairy rings, boats, shortcuts | 12 |
| 30-player-interaction.md | Trading, dueling, following, PvP | 10 |
| 31-chat-social.md | Public/private chat, clan, friends/ignore | 10 |
| 32-minigames.md | Various minigame mechanics | 10 |
| 33-clue-scrolls.md | Clue types, steps, rewards | 10 |
| 34-random-events.md | Event triggers, NPC behavior, rewards | 10 |
| 35-music-audio.md | Track unlocking, area-based music | 10 |
| 36-emotes.md | Emote animations, unlock conditions | 10 |
| 37-pets.md | Pet drops, following, insurance | 10 |
| 38-construction.md | POH rooms, furniture, hotspots, butler | 12 |
| 39-achievements.md | Achievement diaries, requirements, rewards | 10 |
| 40-account-modes.md | Ironman, HCIM, UIM, group restrictions | 10 |
| 41-wilderness-pvp.md | Skull, loot, combat levels, multi | 12 |
| 42-animations.md | Animation IDs, timing, graphic effects | 10 |
| 43-collection-log.md | Log sources, completion tracking | 10 |

**Total: 500+ tests**

---

## Contributing

When adding new tests:

1. Follow the test format exactly (see any existing file for the template)
2. Use the next sequential TEST-ID within the file
3. Always include the ScapeAPI-AI equivalent command
4. Test in OSRS before documenting expected behavior
5. Include specific tick counts, not vague descriptions

# Processing Skills Tests

## Overview
Processing skills transform raw materials into finished products. Cooking, Firemaking, Smithing (smelting), Runecrafting, and Thieving all follow a common pattern with skill-specific unique mechanics. This file tests success rates, failure mechanics, tick timing, and XP values.

## Prerequisites
- 50+ in each processing skill recommended
- Raw food, logs, ores, rune essence
- Tinderbox, pickaxe
- Access to furnaces, altars, NPC targets for thieving

---

## Tests

### TEST-1101: Cooking Success Rate and Burn Rate
**Category:** Cooking
**ScapeAPI Command:** `cook`
**Location:** Lumbridge range (Cook's Assistant completed)
**Requirements:** 45+ Cooking, raw lobsters

**Steps:**
1. Cook 100 raw lobsters on the Lumbridge range
2. Record successes (cooked lobster) vs failures (burnt lobster)
3. Calculate burn rate

**Expected Tick Data:**
- Lobster: requires 40 Cooking, stops burning at 74 (Lumbridge range: 64)
- Burn rate formula: standard success formula with low/high for lobsters
- Each cook attempt: 4 ticks
- On success: raw food -> cooked food + XP (120 for lobster)
- On failure: raw food -> burnt food + 0 XP

**Verification:**
- Burn rate decreases with higher cooking level
- Lumbridge range: lower burn rate than regular fire
- At stop-burn level: 0% failure rate

**ScapeAPI Equivalent:**
```
cook raw lobster
skills
# 120 XP per successful cook
# Burn rate depends on level
```

---

### TEST-1102: Cooking on Fire vs Range
**Category:** Cooking
**ScapeAPI Command:** `cook`
**Location:** Rogues' Den (fire) and Lumbridge (range)
**Requirements:** Raw food, tinderbox, logs

**Steps:**
1. Cook 100 raw swordfish on a regular fire, record burn rate
2. Cook 100 raw swordfish on the Lumbridge range, record burn rate
3. Compare burn rates

**Expected Tick Data:**
- Range provides lower burn rate than fire
- Lumbridge range is even better than standard ranges
- Same cook speed (4 ticks) regardless of heat source
- Same XP per successful cook

**Verification:**
- Range burn rate < fire burn rate at the same level
- Hosidius kitchen even better (+5% success rate)
- Cooking gauntlets further reduce burn rate

**ScapeAPI Equivalent:**
```
cook raw swordfish
# On fire: higher burn rate
# On range: lower burn rate
```

---

### TEST-1103: Firemaking Speed and XP
**Category:** Firemaking
**ScapeAPI Command:** `light`
**Location:** Grand Exchange (open area)
**Requirements:** Tinderbox, various logs

**Steps:**
1. Use tinderbox on a regular log
2. Record tick timing of the fire-lighting animation
3. Record XP gained
4. Repeat with oak, willow, maple, yew, magic logs

**Expected Tick Data:**
- Light animation: 4 ticks
- After lighting, player steps 1 tile west
- Regular log: 40 XP
- Oak: 60 XP, Willow: 90 XP, Maple: 135 XP
- Yew: 202.5 XP, Magic: 303.8 XP
- Cannot light fire on a tile that already has a fire or object

**Verification:**
- XP values match per log type
- 4-tick delay between consecutive fires (line firemaking)
- Player moves west after each fire

**ScapeAPI Equivalent:**
```
light log
skills
# 40 XP for regular log
light oak log
skills
# 60 XP for oak
```

---

### TEST-1104: Smelting Ore into Bars
**Category:** Smithing (Smelting)
**ScapeAPI Command:** `smelt`
**Location:** Any furnace (Edgeville is closest to bank)
**Requirements:** 30+ Smithing, iron ore, coal

**Steps:**
1. Smelt iron ore (1 ore -> 1 bar, 50% success without ring of forging)
2. Record success and failure over 100 attempts
3. Smelt steel bar (1 iron ore + 2 coal -> 1 bar, 100% success)
4. Record XP and tick timing

**Expected Tick Data:**
- Smelting: 4 ticks per action
- Iron bar: 50% success rate (100% with ring of forging)
- On failure: iron ore consumed, no bar produced, no XP
- Steel bar: 100% success, 17.5 XP, requires 30 Smithing
- Mithril bar: 100% success, 30 XP, requires 50 Smithing, 1 mithril + 4 coal
- Blast furnace: halves coal requirement

**Verification:**
- Iron smelting is exactly 50% without ring
- Other ores are 100% success
- Correct XP per bar type

**ScapeAPI Equivalent:**
```
smelt iron bar
# 50% chance of success
# 12.5 XP on success
smelt steel bar
# 100% success
# 17.5 XP
```

---

### TEST-1105: Runecrafting at Altars
**Category:** Runecrafting
**ScapeAPI Command:** `craftrunes`
**Location:** Air altar (south of Falador)
**Requirements:** 1+ Runecrafting, rune essence or pure essence, air talisman or tiara

**Steps:**
1. Fill inventory with 28 rune essence
2. Enter the air altar
3. Craft runes at the altar
4. Record runes produced and XP gained

**Expected Tick Data:**
- Air runes: 1 Runecrafting, 5 XP per essence
- 28 essence = 28 air runes + 140 XP (single craft action)
- At 11 Runecrafting: 2x air runes per essence
- At 22: 3x, at 33: 4x, at 44: 5x, etc. (every 11 levels)
- Craft is instant (1 tick) -- all essence converted at once

**Verification:**
- Correct multiplier based on Runecrafting level
- Total runes = essence count * multiplier
- XP = essence count * 5 (not affected by multiplier)
- All crafted in a single tick

**ScapeAPI Equivalent:**
```
craftrunes air
inventory
# 28 air runes (or more at higher levels)
skills
# 140 Runecrafting XP
```

---

### TEST-1106: Thieving Pickpocket Success Rate
**Category:** Thieving
**ScapeAPI Command:** `pickpocket`
**Location:** Varrock (men), Ardougne (knights)
**Requirements:** Various Thieving levels

**Steps:**
1. Pickpocket a man (1 Thieving required)
2. Record success/failure over 100 attempts
3. Pickpocket an Ardougne knight (55 Thieving required)
4. Record success/failure over 100 attempts

**Expected Tick Data:**
- Man: very high success rate at any level, 8 XP per pickpocket
- Ardougne knight: success rate scales with level, 84.3 XP per success
- On failure: stunned for 5 ticks, take 1-3 damage
- On success: loot + XP on the pickpocket tick
- 4 ticks between pickpocket attempts
- Ardougne diary bonus: +10% success rate with medium diary

**Verification:**
- Success rate matches formula for target type
- Stun duration on failure: exactly 5 ticks
- Damage on failure: fixed per NPC type

**ScapeAPI Equivalent:**
```
pickpocket man
# Very high success rate
# 8 XP per success
pickpocket knight
# Success rate depends on level
# 84.3 XP per success
```

---

### TEST-1107: Thieving Stun and Damage on Failure
**Category:** Thieving
**ScapeAPI Command:** `pickpocket`
**Location:** Ardougne (knights)
**Requirements:** 55+ Thieving

**Steps:**
1. Attempt to pickpocket an Ardougne knight
2. Wait for a failure
3. Record stun duration and damage taken

**Expected Tick Data:**
- Stun: player cannot perform actions for 5 ticks (3 seconds)
- Damage: 1-3 HP (depends on NPC)
- NPC says "What do you think you're doing?" or similar
- Cannot retry during stun
- Stun animation plays on the player

**Verification:**
- Stun is exactly 5 ticks
- Damage is consistent for the NPC type
- Cannot perform any action during stun

**ScapeAPI Equivalent:**
```
pickpocket knight
# On failure: stunned 5 ticks, 1-3 damage
hp
# Check HP decreased
```

---

### TEST-1108: Runecrafting Multiplier Thresholds
**Category:** Runecrafting
**ScapeAPI Command:** `craftrunes`
**Location:** Various altars
**Requirements:** High Runecrafting level

**Steps:**
1. At level 11: craft air runes, verify 2x multiplier
2. At level 22: verify 3x air runes
3. At level 14: craft water runes, verify 2x (water doubles at 19, so 1x at 14)
4. Document multiplier thresholds

**Expected Tick Data:**
- Air: 1x at 1, 2x at 11, 3x at 22, 4x at 33, 5x at 44, 6x at 55, 7x at 66, 8x at 77, 9x at 88, 10x at 99
- Water: 2x at 19, 3x at 38, 4x at 57, 5x at 76, 6x at 95
- Earth: 2x at 26, 3x at 52, 4x at 78
- Fire: 2x at 35, 3x at 70
- Nature: 2x at 91
- Each rune type has different multiplier thresholds

**Verification:**
- Multipliers kick in at exact levels listed
- XP per essence stays the same regardless of multiplier
- Only rune output increases

**ScapeAPI Equivalent:**
```
# At level 44 Runecrafting:
craftrunes air
inventory
# Should have 28 * 5 = 140 air runes from 28 essence
```

---

### TEST-1109: Cooking Gauntlets Effect
**Category:** Cooking
**ScapeAPI Command:** `cook`
**Location:** Any cooking location
**Requirements:** Cooking gauntlets (from Family Crest quest), raw food

**Steps:**
1. Cook 100 raw swordfish WITHOUT cooking gauntlets, record burn count
2. Equip cooking gauntlets
3. Cook 100 raw swordfish WITH cooking gauntlets, record burn count
4. Compare

**Expected Tick Data:**
- Cooking gauntlets reduce the stop-burn level for specific fish:
  - Lobster: 74 -> 64
  - Swordfish: 86 -> 81
  - Monkfish: 92 -> 87
  - Shark: 99 -> 94
- At levels between the two thresholds, burn rate is significantly reduced

**Verification:**
- Noticeable reduction in burn rate with gauntlets
- Stop-burn level lowers by the specified amount
- Only affects lobster, swordfish, monkfish, and shark

**ScapeAPI Equivalent:**
```
equip cooking gauntlets
cook raw swordfish
# Lower burn rate than without gauntlets
```

---

### TEST-1110: Superheat Item Spell (Smelting Without Furnace)
**Category:** Processing via Magic
**ScapeAPI Command:** `alch` variant / `smelt`
**Location:** Anywhere (no furnace needed)
**Requirements:** 43 Magic, nature rune + fire runes, ore in inventory

**Steps:**
1. Cast Superheat Item on iron ore
2. Record bar produced, runes consumed, and XP gained

**Expected Tick Data:**
- Superheat: smelts one ore into a bar using magic
- Rune cost: 1 nature rune + 4 fire runes
- Iron ore: 100% success rate (unlike furnace 50%)
- Grants both Smithing XP (12.5 for iron) AND Magic XP (53)
- 5 ticks per cast
- Coal from inventory is automatically used for higher-tier ores

**Verification:**
- Iron always succeeds with Superheat (guaranteed)
- Both Smithing and Magic XP granted
- Coal is consumed from inventory for steel, mithril, etc.

**ScapeAPI Equivalent:**
```
# Cast Superheat Item on iron ore
smelt iron bar
# 100% success rate via superheat
# 12.5 Smithing XP + 53 Magic XP
```

---

### TEST-1111: Thieving Rogue's Outfit Double Loot
**Category:** Thieving
**ScapeAPI Command:** `pickpocket`
**Location:** Ardougne
**Requirements:** Full Rogue's outfit, 55+ Thieving

**Steps:**
1. Pickpocket Ardougne knights without rogue's outfit, record loot
2. Equip full rogue's outfit (5 pieces)
3. Pickpocket with rogue's outfit, record loot
4. Compare

**Expected Tick Data:**
- Full rogue's outfit: 100% chance to double pickpocket loot
- Each successful pickpocket gives double coins/items
- All 5 pieces required (mask, top, trousers, boots, kit)
- XP is NOT doubled (only loot)
- Works on all pickpocket targets

**Verification:**
- Every successful pickpocket drops double loot
- XP remains the same (not doubled)
- All 5 pieces must be worn

**ScapeAPI Equivalent:**
```
equip rogue mask
equip rogue top
equip rogue trousers
equip rogue boots
equip rogue kit
pickpocket knight
# Double loot on success
```

---

### TEST-1112: Firemaking Line and Obstruction
**Category:** Firemaking
**ScapeAPI Command:** `light`
**Location:** Grand Exchange
**Requirements:** Tinderbox, 28 logs

**Steps:**
1. Stand at the east end of an open area
2. Light 28 logs in succession
3. Record player movement after each fire lit
4. Observe what happens when hitting a wall or obstacle

**Expected Tick Data:**
- After lighting a fire, player moves 1 tile west
- If west tile is blocked (wall, fire, object), player moves to an adjacent open tile
- If completely surrounded, fire cannot be lit (fails)
- 4 ticks per fire
- 28 fires in a row from east to west creates a fire line

**Verification:**
- Player always steps west after lighting
- Obstruction prevents fire lighting
- Cannot light on a tile with an existing fire

**ScapeAPI Equivalent:**
```
light log
# Player moves 1 tile west
# Repeat for each log
pos
# Player should be 28 tiles west of start
```

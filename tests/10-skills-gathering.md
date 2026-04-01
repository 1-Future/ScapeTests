# Gathering Skills Tests

## Overview
Gathering skills follow the pattern: Player + Tool + Node -> Success Roll -> Product + XP. This file tests Mining, Fishing, Woodcutting, Farming, and Hunter mechanics including success rates, depletion, respawn timers, tool tiers, and XP values.

## Prerequisites
- Multiple gathering levels (at least 40+ in each for meaningful tests)
- Tool tiers: bronze through rune/dragon axes, pickaxes, harpoons
- Access to various gathering locations
- Seed dibber, rake, spade for farming

---

## Tests

### TEST-1001: Mining Success Rate Formula
**Category:** Mining
**ScapeAPI Command:** `mine`
**Location:** Mining Guild (coal rocks or mithril rocks)
**Requirements:** 60+ Mining, rune pickaxe

**Steps:**
1. Record mining level
2. Mine iron ore (low = 1, high = 128, level required = 15)
3. Count successes vs failures over 200 attempts
4. Calculate expected success rate

**Expected Tick Data:**
- Success formula: chance = (1 + floor(low * (99 - level) / 98 + high * (level - 1) / 98 + 0.5)) / 256
- Iron at level 60: chance = (1 + floor(1 * 39/98 + 128 * 59/98 + 0.5)) / 256 = (1 + floor(0.398 + 77.06 + 0.5)) / 256 = (1 + 77) / 256 = 78/256 = 30.5%
- Roll happens every 3 ticks (rune pickaxe speed at this level)
- On success: ore appears in inventory, XP granted

**Verification:**
- Success rate within 5% of calculated value over 200 attempts
- Each roll is independent (no streak mechanics)
- Tool tier affects roll frequency, not success rate

**ScapeAPI Equivalent:**
```
mine iron ore
# Success rate ~30% per roll at level 60
# XP: 35 per iron ore
```

---

### TEST-1002: Mining Rock Depletion and Respawn
**Category:** Mining
**ScapeAPI Command:** `mine`
**Location:** Varrock east mine (tin/copper rocks)
**Requirements:** Any pickaxe

**Steps:**
1. Mine a tin rock successfully
2. Record the tick the rock depletes (changes appearance)
3. Wait and record the tick it respawns

**Expected Tick Data:**
- Rock depletes on the successful mine tick
- Depleted rock has a different visual (gray/empty)
- Respawn time varies by ore type:
  - Tin/Copper: ~4 ticks (2.4s)
  - Iron: ~9 ticks (5.4s)
  - Coal: ~49 ticks (29.4s)
  - Mithril: ~200 ticks (2 min)
  - Adamant: ~400 ticks (4 min)
  - Rune: ~1200 ticks (12 min)

**Verification:**
- Respawn time matches expected ticks for the ore type
- Rock visual changes on depletion
- Cannot mine a depleted rock

**ScapeAPI Equivalent:**
```
mine tin ore
# Rock depletes
# Wait ~4 ticks
mine tin ore
# Rock should be available again
```

---

### TEST-1003: Woodcutting Speed by Axe Tier
**Category:** Woodcutting
**ScapeAPI Command:** `chop`
**Location:** Regular trees (Lumbridge)
**Requirements:** Bronze, iron, steel, mithril, adamant, rune axe

**Steps:**
1. Chop a regular tree with bronze axe, record average ticks per log over 50 attempts
2. Repeat with iron, steel, mithril, adamant, rune axes
3. Compare average time per log

**Expected Tick Data:**
- Higher tier axe = more frequent success rolls
- Bronze axe: roll every 8 ticks
- Iron: 7 ticks, Steel: 6, Mithril: 5, Adamant: 4, Rune: 3, Dragon: 2
- Success rate is the same regardless of axe (determined by level and tree)
- Better axe = same success rate but more rolls per time

**Verification:**
- Average time per log decreases with axe tier
- Success rate per roll stays constant (only roll frequency changes)
- Dragon axe special: +3 invisible woodcutting boost

**ScapeAPI Equivalent:**
```
equip bronze axe
chop tree
# Average 8 ticks per attempt
equip rune axe
chop tree
# Average 3 ticks per attempt
```

---

### TEST-1004: Woodcutting Tree Depletion
**Category:** Woodcutting
**ScapeAPI Command:** `chop`
**Location:** Regular and oak trees
**Requirements:** Any axe

**Steps:**
1. Chop a regular tree until it falls
2. Record how many logs obtained before depletion
3. Record respawn time
4. Repeat with oak tree

**Expected Tick Data:**
- Regular tree: always depletes after 1 log, respawn ~59 ticks (35s)
- Oak tree: can yield multiple logs before depletion, respawn ~14 ticks (8.4s)
- Willow: very rarely depletes, respawn ~14 ticks
- Yew: depletes after 1-5 logs, respawn ~100 ticks (60s)
- Magic: depletes after 1 log, respawn ~200 ticks (2 min)

**Verification:**
- Depletion chance per log varies by tree type
- Respawn times are consistent for each tree type
- Tree stump appears on depletion

**ScapeAPI Equivalent:**
```
chop oak tree
# May get multiple logs before depletion
# Respawn ~14 ticks
```

---

### TEST-1005: Fishing Spot Mechanics
**Category:** Fishing
**ScapeAPI Command:** `fish`
**Location:** Barbarian Village (fly fishing), Catherby (lobster, harpoon)
**Requirements:** 40+ Fishing, fly fishing rod + feathers, lobster pot

**Steps:**
1. Start fishing at a fly fishing spot
2. Record XP drops and fish caught per tick cycle
3. Time a full inventory (28 fish) and record total ticks

**Expected Tick Data:**
- Fly fishing: roll every 5 ticks, trout (20 Fishing, 50 XP) or salmon (30 Fishing, 70 XP)
- Lobster: roll every 5 ticks, lobster (40 Fishing, 90 XP)
- Each roll can succeed or fail based on the success formula
- Fish appears in inventory on success tick
- XP granted on success tick

**Verification:**
- Roll frequency matches 5 ticks
- XP per fish matches expected values
- Fishing spot can move (random chance each tick)

**ScapeAPI Equivalent:**
```
fish trout
# Roll every 5 ticks
# On success: 50 XP, trout in inventory
skills
inventory
```

---

### TEST-1006: Fishing Spot Movement
**Category:** Fishing
**ScapeAPI Command:** `fish`
**Location:** Catherby beach
**Requirements:** Any fishing equipment

**Steps:**
1. Start fishing at a spot
2. Record how long the spot stays (ticks)
3. When spot moves, record new location
4. Record distance moved

**Expected Tick Data:**
- Fishing spots move periodically (random timer, typically 100-500 ticks)
- When a spot moves, the player stops fishing and must click the new spot
- Spots move to predefined alternative positions
- Barbarian fishing spots and deep sea spots move less frequently

**Verification:**
- Spot movement interrupts fishing
- Player receives "The fishing spot has moved" message
- Must re-click to resume

**ScapeAPI Equivalent:**
```
fish
# Fishing spot may move
# Must re-target if it moves
nearby
# Find new fishing spot location
```

---

### TEST-1007: Farming Patch Growth Cycle
**Category:** Farming
**ScapeAPI Command:** `plant`, `harvest`
**Location:** Any allotment patch (Falador, Catherby)
**Requirements:** 15+ Farming, potato seed, seed dibber, rake, spade, compost

**Steps:**
1. Rake the allotment patch clean
2. Apply compost
3. Plant potato seed
4. Record the plant time
5. Wait for growth cycles and record each stage change
6. Harvest when fully grown

**Expected Tick Data:**
- Potato growth time: 4 stages x 10 minutes = 40 minutes
- Growth cycle: every 10 minutes (1000 ticks), the patch advances one stage
- Disease check: each cycle has a chance of disease (compost reduces this)
- Fully grown: can harvest 3-5 potatoes (compost increases yield)
- Farming XP: 8 XP per seed planted, 9 XP per potato harvested

**Verification:**
- Growth cycle is exactly 10 minutes per stage for allotments
- Disease rate reduced by compost type
- Yield varies but averages ~3 with regular compost

**ScapeAPI Equivalent:**
```
plant potato seed
# Wait 40 minutes
harvest
# 3-5 potatoes harvested
# 8 XP plant + 9 XP per potato harvested
```

---

### TEST-1008: Hunter Box Trap Mechanics
**Category:** Hunter
**ScapeAPI Command:** N/A (complex interaction)
**Location:** Piscatoris hunter area (chinchompa hunting ground)
**Requirements:** 63+ Hunter, box traps

**Steps:**
1. Set down a box trap
2. Record tick when trap is placed
3. Wait for a chinchompa to walk into range
4. Record trap activation tick
5. Check trap for caught creature

**Expected Tick Data:**
- Trap placement: 3 ticks
- Chinchompa interaction: random, based on proximity and success formula
- Trap check every 4 ticks
- On success: creature caught, trap collapses
- On failure: creature escapes, trap remains
- Max traps: Hunter level / 20 + 1 (max 5 at 80+, 6 in hunter guild)

**Verification:**
- Number of traps matches level-based limit
- Catch rate uses standard success formula
- Trap collapse animation on catch
- XP granted on successful catch (315 XP for red chinchompa)

**ScapeAPI Equivalent:**
```
# Set box trap
# Wait for catch
# 315 XP per red chinchompa
```

---

### TEST-1009: Mining Guild Invisible Boost
**Category:** Guild Bonuses
**ScapeAPI Command:** `mine`
**Location:** Mining Guild (requires 60 Mining)
**Requirements:** 60+ Mining

**Steps:**
1. Mine coal outside the Mining Guild, record success rate over 100 rolls
2. Enter the Mining Guild
3. Mine coal inside, record success rate over 100 rolls
4. Compare rates

**Expected Tick Data:**
- Mining Guild provides +7 invisible mining boost
- At 60 Mining: effective level becomes 67 inside the guild
- Success rate should be noticeably higher inside the guild
- Also: rock respawn times are halved in the Mining Guild

**Verification:**
- Success rate matches formula with level + 7
- Rock respawn is 50% faster inside the guild
- ScapeAPI-AI must apply guild bonuses

**ScapeAPI Equivalent:**
```
# Outside guild at level 60:
mine coal
# Inside guild at effective level 67:
mine coal
# Higher success rate inside guild
```

---

### TEST-1010: XP Per Gathering Action
**Category:** XP Verification
**ScapeAPI Command:** `skills`
**Location:** Various gathering locations
**Requirements:** Various levels and tools

**Steps:**
1. Record current Mining XP
2. Mine 10 tin ore (17.5 XP each)
3. Verify Mining XP increased by 175
4. Record current Woodcutting XP
5. Chop 10 regular logs (25 XP each)
6. Verify Woodcutting XP increased by 250

**Expected Tick Data:**
- Tin ore: 17.5 XP per ore
- Copper ore: 17.5 XP
- Iron ore: 35 XP
- Coal: 50 XP
- Regular log: 25 XP
- Oak log: 37.5 XP
- Willow log: 67.5 XP
- Raw shrimp: 10 XP
- Raw trout: 50 XP
- Raw lobster: 90 XP

**Verification:**
- XP values are exact (can be fractional, tracked internally)
- Total XP matches count * XP per resource
- No bonus XP unless wearing XP outfit

**ScapeAPI Equivalent:**
```
skills
mine tin ore
# Mine 10 ores
skills
# Mining XP should increase by 175
```

---

### TEST-1011: Prospector Outfit XP Bonus
**Category:** Outfit Bonuses
**ScapeAPI Command:** `mine`
**Location:** Mining Guild or any mine
**Requirements:** Full Prospector outfit (helmet, jacket, legs, boots)

**Steps:**
1. Mine without prospector, record XP per action
2. Equip full prospector set
3. Mine the same ore, record XP per action
4. Compare

**Expected Tick Data:**
- Prospector set: +2.5% total Mining XP when full set worn
- Helmet: +0.4%, Jacket: +0.8%, Legs: +0.6%, Boots: +0.2%, Set bonus: +0.5%
- A 50 XP action becomes 51.25 XP (50 * 1.025)
- Partial set gives partial bonus (no set bonus without full set)

**Verification:**
- 2.5% XP bonus with full set
- Fractional XP tracked internally
- Set bonus only with all 4 pieces

**ScapeAPI Equivalent:**
```
equip prospector helmet
equip prospector jacket
equip prospector legs
equip prospector boots
mine coal
skills
# XP should be 50 * 1.025 = 51.25 per coal
```

---

### TEST-1012: Gem Finding While Mining
**Category:** Secondary Drops
**ScapeAPI Command:** `mine`
**Location:** Any mine
**Requirements:** Any pickaxe

**Steps:**
1. Mine rocks for 500+ successful mines
2. Record any uncut gems received
3. Calculate gem drop rate

**Expected Tick Data:**
- While mining, there is a chance to find an uncut gem instead of ore
- Base gem chance: 1/256 per mining action
- Charged amulet of glory: 1/86
- Gems: uncut sapphire > emerald > ruby > diamond (rarity increases)
- Gem replaces the ore (no ore received on gem rolls)

**Verification:**
- Gem rate approximately 1/256 without glory
- Approximately 1/86 with glory
- Gem tier distribution matches expected ratios

**ScapeAPI Equivalent:**
```
mine
# Occasionally receive uncut gems instead of ore
inventory
# Check for gems
```

---

### TEST-1013: Bird Nest Drops While Woodcutting
**Category:** Secondary Drops
**ScapeAPI Command:** `chop`
**Location:** Any tree
**Requirements:** Any axe

**Steps:**
1. Chop trees for 500+ successful chops
2. Record any bird nests dropped
3. Note nest types (seed, ring, empty, clue)

**Expected Tick Data:**
- Bird nest drop chance: 1/256 per log chopped
- Nests appear on the ground under the player
- Nests despawn after 30 seconds if not picked up
- Nest types: seed nest, ring nest, empty nest, clue nest
- Notification message when a nest falls

**Verification:**
- Nest rate approximately 1/256
- Various nest types with different contents
- Must pick up quickly before despawn

**ScapeAPI Equivalent:**
```
chop
# Occasionally a bird nest falls
pickup bird nest
inventory
```

---

### TEST-1014: Farming Disease and Protection
**Category:** Farming
**ScapeAPI Command:** `plant`
**Location:** Any farming patch
**Requirements:** Seeds, compost types, nearby farmer for payment

**Steps:**
1. Plant without compost, record disease rate
2. Plant with regular compost, record disease rate
3. Plant with supercompost, record disease rate
4. Pay a farmer for full protection, verify no disease

**Expected Tick Data:**
- No compost: ~22% disease chance per growth cycle
- Regular compost: ~11% disease chance
- Supercompost: ~5% disease chance
- Ultracompost: ~2.5% disease chance
- Farmer protection: 0% disease chance (payment required per patch)

**Verification:**
- Disease rates match expected percentages
- Compost reduces disease chance by ~50% per tier
- Farmer payment fully protects the patch

**ScapeAPI Equivalent:**
```
plant potato seed
# Without compost: higher disease rate
# With supercompost: much lower disease rate
```

---

### TEST-1015: Competition at Mining Rocks
**Category:** Competition
**ScapeAPI Command:** `mine`
**Location:** Populated mining area
**Requirements:** Another player mining the same rock

**Steps:**
1. Both players mine the same rock
2. Record who gets the ore
3. Record whether the rock depletes for both

**Expected Tick Data:**
- Multiple players CAN mine the same rock simultaneously
- Only one player receives ore when rock depletes
- The player whose success roll triggers the depletion gets the ore
- Rock depletes for everyone at the same time
- First successful roll wins

**Verification:**
- Competition is real: faster/higher level players have advantage
- Rock depletion is shared (everyone sees it deplete)
- Shooting star and amethyst rocks work differently (personal depletion)

**ScapeAPI Equivalent:**
```
mine iron ore
# If another player mines the same rock
# Only one gets the ore
```

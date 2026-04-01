# Movement Tests

## Overview
Movement in OSRS is tile-based with pathfinding calculated server-side. Walking moves 1 tile per tick, running moves 2. This file tests movement speeds, pathfinding behavior, obstacle interaction, run energy mechanics, and teleportation. All movement must resolve identically in ScapeAPI-AI.

## Prerequisites
- Various Agility levels for shortcut tests (recommended 70+)
- Graceful outfit (for weight/energy tests)
- Stamina potions
- Runes for teleport spells (law runes, fire runes, air runes)
- Access to fairy ring network (completion of A Fairy Tale Part II started)
- Rope, axe for obstacle tests

---

## Tests

### TEST-0201: Walk Speed Measurement
**Category:** Base Movement
**ScapeAPI Command:** `w` (walk direction)
**Location:** Lumbridge castle courtyard (flat, no obstacles)
**Requirements:** Run toggled OFF

**Steps:**
1. Note starting coordinates
2. Click a tile 10 tiles north in a straight line
3. Record position each tick until arrival

**Expected Tick Data:**
- Y coordinate increases by 1 each tick
- 10 ticks to travel 10 tiles (6.0 seconds)
- No animation changes beyond walking
- Run energy does not change while walking

**Verification:**
- Exactly 1 tile per tick
- Arrival tick = start tick + 10

**ScapeAPI Equivalent:**
```
pos
n
n
n
n
n
n
n
n
n
n
pos
```

---

### TEST-0202: Run Speed Measurement
**Category:** Base Movement
**ScapeAPI Command:** `run` then directional
**Location:** Lumbridge castle courtyard
**Requirements:** Run toggled ON, 100% energy

**Steps:**
1. Toggle run on
2. Note starting coordinates
3. Click a tile 10 tiles north
4. Record position each tick

**Expected Tick Data:**
- Y coordinate increases by 2 each tick
- 5 ticks to travel 10 tiles (3.0 seconds)
- Run energy decreases each tick

**Verification:**
- Exactly 2 tiles per tick while running
- Arrival tick = start tick + 5

**ScapeAPI Equivalent:**
```
run
pos
n
n
n
n
n
pos
energy
```

---

### TEST-0203: Run Energy Drain Rate
**Category:** Energy System
**ScapeAPI Command:** `energy`
**Location:** Open area
**Requirements:** Run on, known weight, known Agility level

**Steps:**
1. Record current Agility level, total weight, and run energy
2. Toggle run on
3. Run in a straight line for 50 ticks
4. Record energy each tick

**Expected Tick Data:**
- Energy drain per step (every 2 ticks): floor((67 + weight) * (300 - agility) / 300)
- Energy is measured 0-10000 (displayed as 0-100%)
- At 0 kg weight, 1 Agility: drain ~97 per step
- At 0 kg weight, 99 Agility: drain ~45 per step

**Verification:**
- Drain per step matches the formula exactly
- Energy cannot go below 0
- When energy hits 0, player automatically stops running

**ScapeAPI Equivalent:**
```
energy
run
# Move 50 tiles
energy
# Compare drain amount with formula
```

---

### TEST-0204: Run Energy Restoration Rate
**Category:** Energy System
**ScapeAPI Command:** `energy`
**Location:** Standing still anywhere
**Requirements:** Run energy below 50%

**Steps:**
1. Drain run energy by running
2. Stop and stand still
3. Record energy value each tick for 100 ticks

**Expected Tick Data:**
- Restoration per tick while standing: floor(agility_level / 6 + 8)
- At 99 Agility: ~24 per tick
- At 1 Agility: ~8 per tick
- Restoration occurs every tick while stationary or walking

**Verification:**
- Restoration rate matches formula
- Rate is consistent per tick
- Walking also restores energy (same rate as standing)

**ScapeAPI Equivalent:**
```
energy
# Wait 60 ticks
energy
# Calculate restoration rate
```

---

### TEST-0205: Weight Impact on Energy Drain
**Category:** Energy System
**ScapeAPI Command:** `energy`
**Location:** Open area
**Requirements:** Varying amounts of heavy items (ores, bars)

**Steps:**
1. Run with 0 kg carried, record drain rate
2. Run with 15 kg carried, record drain rate
3. Run with 30 kg carried, record drain rate
4. Compare all three

**Expected Tick Data:**
- 0 kg: drain = floor(67 * (300 - agility) / 300)
- 15 kg: drain = floor(82 * (300 - agility) / 300)
- 30 kg: drain = floor(97 * (300 - agility) / 300)
- Heavier loads drain faster

**Verification:**
- Each weight level shows proportionally higher drain
- Negative weight (graceful below 0 kg) uses 0 as floor

**ScapeAPI Equivalent:**
```
# Equip heavy items
inventory
energy
run
# Move and check drain
energy
```

---

### TEST-0206: Graceful Outfit Energy Bonus
**Category:** Energy System
**ScapeAPI Command:** `energy`
**Location:** Open area
**Requirements:** Full Graceful outfit (hood, top, legs, gloves, boots, cape)

**Steps:**
1. Record restoration rate without graceful
2. Equip full graceful set
3. Record restoration rate with graceful
4. Compare

**Expected Tick Data:**
- Without graceful: restore = floor(agility / 6 + 8)
- With full graceful: restore = floor((agility / 6 + 8) * 1.3)
- 30% bonus only applies with ALL 6 pieces equipped
- Weight reduction: -23 kg total (-3 hood, -5 top, -4 legs, -3 gloves, -4 boots, -4 cape)

**Verification:**
- Full set bonus is exactly 30% increased restoration
- Removing any single piece removes the 30% bonus
- Weight reduction applies per piece independently

**ScapeAPI Equivalent:**
```
equip graceful hood
equip graceful top
equip graceful legs
equip graceful gloves
equip graceful boots
equip graceful cape
energy
# Wait and measure restoration
```

---

### TEST-0207: Stamina Potion Effect
**Category:** Energy System
**ScapeAPI Command:** `drink stamina`
**Location:** Open area
**Requirements:** Stamina potion

**Steps:**
1. Drink a stamina potion
2. Run and record energy drain per tick
3. Compare with normal drain rate

**Expected Tick Data:**
- Stamina effect lasts 200 ticks (2 minutes)
- Drain rate reduced by 70% during the effect
- Stamina drain = floor(normal_drain * 0.3)
- Effect timer visible in game (buff icon)

**Verification:**
- Drain rate is exactly 30% of normal during stamina effect
- Effect expires after exactly 200 ticks
- After expiry, drain returns to normal

**ScapeAPI Equivalent:**
```
drink stamina
energy
run
# Move and check drain
energy
# Drain should be 70% less
```

---

### TEST-0208: Diagonal Movement
**Category:** Pathfinding
**ScapeAPI Command:** `ne`, `nw`, `se`, `sw`
**Location:** Open flat area
**Requirements:** None

**Steps:**
1. Note starting coordinates (x, y)
2. Click a tile that is 5 tiles north and 5 tiles east (diagonal)
3. Record position each tick

**Expected Tick Data:**
- Diagonal movement covers 1 tile in each axis per tick (walking) or 2 per tick (running)
- The path alternates or moves diagonally each tick
- Walking: effectively moves sqrt(2) distance per tick diagonally
- Diagonal movement takes same number of ticks as the longer axis distance

**Verification:**
- Diagonal movement processes both x and y changes per tick
- 5 diagonal tiles = 5 ticks walking

**ScapeAPI Equivalent:**
```
pos
ne
ne
ne
ne
ne
pos
# x+5, y+5 from start
```

---

### TEST-0209: Pathfinding Around Obstacles
**Category:** Pathfinding
**ScapeAPI Command:** `goto [x] [y]`
**Location:** Lumbridge castle (walls, doors, furniture)
**Requirements:** None

**Steps:**
1. Stand inside Lumbridge castle on the ground floor
2. Click on a tile on the opposite side of a wall
3. Observe the pathfinding route taken
4. Record total ticks to arrive

**Expected Tick Data:**
- Player pathfinds around the wall through the nearest opening
- Path is calculated server-side each tick
- Total distance is longer than straight-line distance
- Each tick moves 1 tile (walking) along the calculated path

**Verification:**
- Player does not walk through walls
- Path recalculates if obstacles change
- ScapeAPI-AI pathfinding must respect wall collision

**ScapeAPI Equivalent:**
```
goto 3222 3218
# Player should pathfind around obstacles
pos
```

---

### TEST-0210: Door Interaction
**Category:** Obstacle Interaction
**ScapeAPI Command:** `open door`
**Location:** Lumbridge castle (any closed door)
**Requirements:** None

**Steps:**
1. Stand adjacent to a closed door
2. Click the door to open it
3. Walk through
4. Record tick of door open and tick of movement through

**Expected Tick Data:**
- Door open animation plays on the interaction tick
- Door state changes from closed to open on that tick
- Player can walk through on the next tick
- Door may close automatically after a set number of ticks

**Verification:**
- Door interaction takes 1 tick
- Movement through an open door is unobstructed
- Closed doors block pathfinding

**ScapeAPI Equivalent:**
```
open door
n
# Walk through opened door
```

---

### TEST-0211: Gate Interaction
**Category:** Obstacle Interaction
**ScapeAPI Command:** `open gate`
**Location:** Lumbridge cow pen gate
**Requirements:** None

**Steps:**
1. Stand adjacent to the Lumbridge cow pen gate
2. Open the gate
3. Walk through
4. Record timing

**Expected Tick Data:**
- Gate opens on interaction tick
- Gate occupies 2 tiles (double gate)
- Path through gate is available on the next tick
- Gate may close automatically

**Verification:**
- Gate interaction is 1 tick
- Both gate tiles become passable when open

**ScapeAPI Equivalent:**
```
open gate
e
# Walk through gate
```

---

### TEST-0212: Agility Shortcut (Stile/Climb)
**Category:** Shortcuts
**ScapeAPI Command:** `agility` or interaction
**Location:** Falador agility shortcut (crumbling wall, 5 Agility)
**Requirements:** 5+ Agility

**Steps:**
1. Approach the crumbling wall shortcut
2. Click to climb over
3. Record tick of start, animation duration, and tick of completion

**Expected Tick Data:**
- Shortcut interaction starts on click tick
- Climb animation plays (specific animation ID)
- Player appears on the other side after animation completes
- Total shortcut takes 2-4 ticks depending on the specific shortcut

**Verification:**
- Shortcut blocks movement during animation
- Player coordinates change to the other side on completion tick
- Cannot use shortcut below required Agility level

**ScapeAPI Equivalent:**
```
# Navigate to shortcut
pos
# Use shortcut
pos
# Verify coordinates changed
```

---

### TEST-0213: Teleport Spell (Lumbridge Home Teleport)
**Category:** Teleportation
**ScapeAPI Command:** `teleport lumbridge`
**Location:** Anywhere
**Requirements:** None (home teleport has no rune cost)

**Steps:**
1. Note starting coordinates
2. Cast Home Teleport
3. Record animation start tick, teleport tick, and arrival coordinates

**Expected Tick Data:**
- Home teleport has a long cast animation (~16 ticks / ~10 seconds)
- Player is teleported on the completion tick
- Arrival coordinates are Lumbridge spawn point
- Animation can be interrupted by combat or movement

**Verification:**
- Cast time is correct number of ticks
- Arrival coordinates match Lumbridge spawn
- Interruption cancels the teleport

**ScapeAPI Equivalent:**
```
pos
teleport lumbridge
pos
# Verify at Lumbridge spawn coordinates
```

---

### TEST-0214: Teleport Spell (Varrock Teleport)
**Category:** Teleportation
**ScapeAPI Command:** `teleport varrock`
**Location:** Anywhere below wilderness level 20
**Requirements:** 25 Magic, 1 law rune, 3 air runes, 1 fire rune

**Steps:**
1. Note starting coordinates
2. Cast Varrock Teleport
3. Record cast delay and arrival coordinates

**Expected Tick Data:**
- Standard teleport cast time: 5 ticks (3 seconds)
- Runes consumed on the cast tick
- Teleport animation plays during the 5-tick delay
- Player coordinates change to Varrock square on completion tick
- Magic XP granted on the cast tick (35 XP for Varrock teleport)

**Verification:**
- 5-tick cast delay
- Correct rune consumption
- Correct arrival coordinates
- Correct XP amount

**ScapeAPI Equivalent:**
```
teleport varrock
pos
# Verify at Varrock center square
skills
# Verify Magic XP gained
inventory
# Verify runes consumed
```

---

### TEST-0215: Fairy Ring Teleportation
**Category:** Teleportation
**ScapeAPI Command:** `teleport [fairy ring code]`
**Location:** Any fairy ring
**Requirements:** Started A Fairy Tale Part II, dramen or lunar staff equipped

**Steps:**
1. Equip dramen staff
2. Use a fairy ring
3. Enter code CKR (south of Tai Bwo Wannai)
4. Record teleport timing and arrival coordinates

**Expected Tick Data:**
- Fairy ring interaction takes 1-2 ticks
- Code entry is instant (UI interaction)
- Teleport animation plays for 3-4 ticks
- Player arrives at the destination fairy ring coordinates
- No runes consumed

**Verification:**
- Arrival coordinates match the fairy ring destination for code CKR
- Cannot use fairy ring without staff equipped (unless quest complete)
- Invalid codes produce an error message

**ScapeAPI Equivalent:**
```
equip dramen staff
teleport ckr
pos
# Verify at Tai Bwo Wannai fairy ring
```

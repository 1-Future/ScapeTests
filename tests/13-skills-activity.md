# Activity Skills Tests

## Overview
Activity skills follow the pattern: perform action in context = XP. Unlike gathering/processing, they do not produce tradeable items. This file tests Agility courses, Thieving stalls/chests, and Construction training mechanics including failure rates, course completion, and unique rewards.

## Prerequisites
- 50+ Agility for mid-level courses
- Access to rooftop courses (Seers' Village, Pollnivneach)
- Thieving levels for stall/chest targets
- Construction materials and POH access

---

## Tests

### TEST-1301: Agility Course Completion (Gnome Stronghold)
**Category:** Agility Courses
**ScapeAPI Command:** N/A (complex navigation)
**Location:** Gnome Stronghold Agility Course
**Requirements:** 1+ Agility

**Steps:**
1. Start the Gnome Stronghold course at the log balance
2. Complete each obstacle in order
3. Record tick timing for each obstacle
4. Record total XP for a full lap

**Expected Tick Data:**
- Log balance: 7.5 XP, ~6 ticks
- Obstacle net: 7.5 XP, ~4 ticks
- Tree branch (up): 5 XP, ~3 ticks
- Balancing rope: 7.5 XP, ~6 ticks
- Tree branch (down): 5 XP, ~3 ticks
- Obstacle net: 7.5 XP, ~4 ticks
- Obstacle pipe: 7.5 XP, ~6 ticks
- Lap bonus: 39 XP (only if all obstacles completed in order)
- Total per lap: ~86.5 XP

**Verification:**
- Lap bonus only awarded for completing ALL obstacles in order
- Skipping an obstacle means no lap bonus
- Individual obstacle XP is always granted

**ScapeAPI Equivalent:**
```
# Navigate through course
# Each obstacle grants XP
# Full lap bonus: 39 XP
```

---

### TEST-1302: Agility Obstacle Failure
**Category:** Agility Courses
**ScapeAPI Command:** N/A
**Location:** Seers' Village rooftop course
**Requirements:** 60+ Agility

**Steps:**
1. Attempt obstacles on a course above your comfortable level
2. Record any failures
3. On failure: record damage taken, fall location, and tick timing

**Expected Tick Data:**
- Failure chance decreases with higher Agility level
- On failure: player falls to a lower position
- Damage taken: varies by obstacle (typically 1-6 HP)
- Must restart from the fall point (no lap bonus)
- Some obstacles cannot fail (0% failure at sufficient level)

**Verification:**
- Failure rate decreases with level
- Damage and fall position are consistent per obstacle
- No XP granted for failed obstacles

**ScapeAPI Equivalent:**
```
# Attempt obstacle
# If fail: take damage, fall to ground level
# No obstacle XP on failure
```

---

### TEST-1303: Marks of Grace Spawning
**Category:** Agility Rewards
**ScapeAPI Command:** N/A
**Location:** Any rooftop agility course
**Requirements:** Appropriate Agility level for the course

**Steps:**
1. Complete rooftop course laps
2. Record mark of grace spawns
3. Calculate average marks per lap

**Expected Tick Data:**
- Marks spawn randomly on rooftop obstacle completion
- Approximately 1 mark per 3-4 laps on level-appropriate courses
- Marks appear as a glowing item on the obstacle
- Must be picked up within 10 minutes (despawn)
- Reduced spawn rate if your level is 20+ above the course requirement

**Verification:**
- Mark spawn rate approximately 1 per 3-4 laps at appropriate level
- Reduced rate at high levels (20+ above course)
- Each mark is worth 1 mark of grace

**ScapeAPI Equivalent:**
```
# Complete rooftop laps
# Marks of grace spawn occasionally
pickup mark of grace
inventory
```

---

### TEST-1304: Run Energy Restoration by Agility Level
**Category:** Run Energy
**ScapeAPI Command:** `energy`
**Location:** Any area
**Requirements:** Various Agility levels (test at 1, 50, 99)

**Steps:**
1. Drain run energy to 0%
2. Stand still and time restoration to 50%
3. Record restoration rate

**Expected Tick Data:**
- Restore per tick = floor(agility_level / 6 + 8)
- At level 1: 8/tick, 0% to 100% takes ~125 seconds
- At level 50: 16/tick, ~62 seconds
- At level 99: 24/tick, ~42 seconds
- Energy measured as 0-10000 internally

**Verification:**
- Restoration rate matches formula exactly
- Higher Agility = significantly faster recovery
- Formula: floor(level / 6 + 8) per tick

**ScapeAPI Equivalent:**
```
energy
# 0%
# Wait and measure
energy
# Calculate ticks elapsed and energy gained
```

---

### TEST-1305: Thieving Stall Stealing
**Category:** Thieving
**ScapeAPI Command:** `pickpocket` variant
**Location:** Ardougne market stalls
**Requirements:** Various Thieving levels

**Steps:**
1. Steal from a cake stall (5 Thieving, 16 XP)
2. Record tick timing, XP, and loot
3. Steal from a silk stall (20 Thieving, 24 XP)
4. Record guard aggro behavior

**Expected Tick Data:**
- Stall stealing: 4 ticks per action
- Cake stall: 16 XP, cake/bread/chocolate cake
- Silk stall: 24 XP, silk
- Guards may spot you and become aggressive
- 5-second respawn for stall stock after theft
- Cannot steal from an empty stall

**Verification:**
- Stall respawn time is consistent
- Guard aggro range and behavior
- XP per steal matches expected values

**ScapeAPI Equivalent:**
```
# Steal from stall
# 16 XP per cake stall theft
# Guard may attack
```

---

### TEST-1306: Construction Room Addition
**Category:** Construction
**ScapeAPI Command:** `house`
**Location:** Player-owned house (building mode)
**Requirements:** Construction level for desired room, coins

**Steps:**
1. Enter POH in building mode
2. Walk to a door hotspot
3. Select "Build" to add a new room
4. Choose room type (e.g., kitchen at 5 Construction, 5000 gp)
5. Record room placement

**Expected Tick Data:**
- Room cost: varies by type (kitchen 5000 gp, workshop 10000 gp)
- Room appears instantly after payment
- Connected to existing rooms via doors
- Max rooms depends on Construction level
- Rooms can be rotated before placement

**Verification:**
- Correct GP cost deducted
- Room appears in the chosen direction
- Cannot exceed max room count

**ScapeAPI Equivalent:**
```
house
# Build mode
# Add room
# GP deducted
```

---

### TEST-1307: Construction Furniture Removal
**Category:** Construction
**ScapeAPI Command:** `house`
**Location:** POH (building mode)
**Requirements:** Existing furniture in POH

**Steps:**
1. Enter building mode
2. Right-click furniture and select "Remove"
3. Record materials returned (if any)

**Expected Tick Data:**
- Furniture removal is instant (1 tick)
- No materials are returned on removal
- Hotspot becomes empty again
- Can immediately build new furniture in the same spot
- Only works in building mode

**Verification:**
- Materials are NOT refunded on removal
- Hotspot reverts to empty state
- Build mode required for removal

**ScapeAPI Equivalent:**
```
house
# Remove furniture
# No materials returned
# Hotspot is now empty
```

---

### TEST-1308: Agility Shortcut Level Requirements
**Category:** Agility Shortcuts
**ScapeAPI Command:** N/A
**Location:** Various shortcuts throughout the world
**Requirements:** Various Agility levels

**Steps:**
1. Attempt Taverly dungeon pipe (70 Agility)
2. With 69 Agility: should fail (cannot use)
3. With 70+ Agility: should succeed
4. Record shortcut usage timing

**Expected Tick Data:**
- Cannot use shortcut below required level
- Message: "You need an Agility level of 70 to use this shortcut"
- Successful use: 2-4 ticks depending on shortcut type
- No failure once requirements are met (100% success)
- Some shortcuts require additional items (rope, axe)

**Verification:**
- Level requirement is strict (no boosts work for most shortcuts)
- Some shortcuts allow boostable levels (summer pies)
- ScapeAPI-AI must check level requirements

**ScapeAPI Equivalent:**
```
# Attempt shortcut at correct level
# Passes through in 2-4 ticks
# Cannot use below required level
```

---

### TEST-1309: Construction Contract XP Bonus
**Category:** Construction
**ScapeAPI Command:** `house`
**Location:** Mahogany Homes NPC (Falador, Varrock, Hosidius, Ardougne)
**Requirements:** 30+ Construction, planks, steel bars

**Steps:**
1. Get a contract from Amy in Falador
2. Travel to the assigned house
3. Repair the requested furniture items
4. Return to claim reward

**Expected Tick Data:**
- Contract provides bonus XP beyond normal building
- Each repair action: 3-4 ticks
- Materials consumed per repair
- Reward: Construction XP + points for Carpenter's Outfit
- Points can buy the 2.5% XP outfit

**Verification:**
- Contract XP bonus is higher than equivalent POH building
- Points earned per contract tier
- Materials consumed match repair requirements

**ScapeAPI Equivalent:**
```
# Get contract
# Repair furniture
# Claim reward XP + points
```

---

### TEST-1310: Thieving Chest Looting
**Category:** Thieving
**ScapeAPI Command:** N/A
**Location:** Rogues' Castle (wilderness) or Dorgesh-Kaan
**Requirements:** 84+ Thieving for Rogues' Castle

**Steps:**
1. Navigate to a chest requiring Thieving to open
2. Attempt to open/loot the chest
3. Record loot, XP, and respawn time

**Expected Tick Data:**
- Chest opening: 2 ticks
- Rogues' Castle chest: various loot (coins, gems, equipment)
- XP per successful loot
- Chest has a respawn timer after looting
- Cannot re-loot before respawn

**Verification:**
- Loot table matches expected drops
- Respawn timer is consistent
- Level requirement enforced

**ScapeAPI Equivalent:**
```
# Open chest
# Loot received + XP
# Chest respawns after timer
```

---

### TEST-1311: Agility Lap Bonus Mechanism
**Category:** Agility Courses
**ScapeAPI Command:** N/A
**Location:** Any agility course
**Requirements:** Appropriate Agility level

**Steps:**
1. Complete a full lap of a course
2. Record XP on the final obstacle (includes lap bonus)
3. Restart the course but skip one obstacle
4. Record XP on the final obstacle (no lap bonus)

**Expected Tick Data:**
- Lap bonus: extra XP awarded only when ALL obstacles are completed in order
- If any obstacle is skipped, lap bonus is forfeited
- The bonus is added to the XP of the last obstacle
- Example: Seers' Village last obstacle normally 25 XP, lap bonus adds 435 XP

**Verification:**
- Full lap: total XP includes lap bonus
- Incomplete lap: only individual obstacle XP
- Order matters: must be sequential

**ScapeAPI Equivalent:**
```
# Complete full lap
# Extra XP on final obstacle
# Skip an obstacle: no bonus
```

---

### TEST-1312: Weight Reduction and Run Energy
**Category:** Weight System
**ScapeAPI Command:** `energy`
**Location:** Open area
**Requirements:** Graceful outfit, heavy items

**Steps:**
1. Run with full graceful (-23 kg weight): record drain rate
2. Run with full inventory of gold ore (+30 kg): record drain rate
3. Compare energy consumption

**Expected Tick Data:**
- Drain formula: floor((67 + weight) * (300 - agility) / 300)
- Weight 0 (or negative, floors to 0): drain = floor(67 * (300 - agility) / 300)
- Weight 30: drain = floor(97 * (300 - agility) / 300)
- Graceful: total weight reduction plus 30% regen bonus with full set
- Negative weight counts as 0 for drain calculation

**Verification:**
- Heavier weight = faster drain
- Negative weight does NOT reduce drain below 0-weight rate
- Graceful 30% regen bonus is separate from weight reduction

**ScapeAPI Equivalent:**
```
equip graceful hood
equip graceful top
equip graceful legs
equip graceful gloves
equip graceful boots
equip graceful cape
energy
run
# Record drain rate with graceful
```

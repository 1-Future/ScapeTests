# Tick System Tests

## Overview
The tick system is the heartbeat of the game engine. Every action in OSRS resolves on a 0.6-second game tick. This file tests tick timing accuracy, action queue behavior, tick manipulation, combat tick interactions, and processing priority order. Getting the tick system right is foundational -- every other system depends on it.

## Prerequisites
- Any combat stats (some tests need 50+ in gathering skills)
- Tinderbox, knife, logs (for tick manipulation tests)
- Access to a fishing spot and trees (Barbarian Village works for both)
- A weapon with known attack speed (scimitar = 4 ticks, longsword = 5 ticks)
- Food (lobsters or better)
- Super attack potion

---

## Tests

### TEST-0101: Base Tick Rate Measurement
**Category:** Core Timing
**ScapeAPI Command:** `pos` (repeated)
**Location:** Any bank area (Grand Exchange)
**Requirements:** None

**Steps:**
1. Stand still at the Grand Exchange
2. Start ScapeTickTracker recording
3. Wait 60 seconds without any input
4. Stop recording

**Expected Tick Data:**
- Exactly 100 ticks recorded over 60 seconds (60 / 0.6 = 100)
- Each tick boundary is 600ms apart (+-10ms for client variance)
- Player position remains constant across all ticks
- No animations, no XP drops, no inventory changes

**Verification:**
- Count total ticks in the recording period
- Measure average tick interval -- must be 600ms
- ScapeAPI-AI tick rate must be configured to 0.6s

**ScapeAPI Equivalent:**
```
pos
# Wait, repeat
pos
# Verify tick counter advances by 1 per 0.6s
```

---

### TEST-0102: Walking Movement Per Tick
**Category:** Movement Timing
**ScapeAPI Command:** `w` (walk west)
**Location:** Any open flat area (Lumbridge field)
**Requirements:** Run toggled OFF

**Steps:**
1. Toggle run off
2. Stand on a known tile (note coordinates)
3. Click a tile exactly 5 tiles west
4. Record tick data during the walk

**Expected Tick Data:**
- Player moves 1 tile per tick while walking
- Total walk takes 5 ticks (3.0 seconds)
- Each tick shows x-coordinate decreasing by 1
- No animation ID for walking (or walking animation ID if tracked)

**Verification:**
- Confirm 1 tile/tick movement rate
- ScapeAPI-AI `w` command must move 1 tile per tick

**ScapeAPI Equivalent:**
```
pos
w
w
w
w
w
pos
# X coordinate should differ by 5
```

---

### TEST-0103: Running Movement Per Tick
**Category:** Movement Timing
**ScapeAPI Command:** `run` then `w`
**Location:** Any open flat area (Lumbridge field)
**Requirements:** Run energy above 50%

**Steps:**
1. Toggle run on
2. Stand on a known tile (note coordinates)
3. Click a tile exactly 10 tiles east
4. Record tick data during the run

**Expected Tick Data:**
- Player moves 2 tiles per tick while running
- Total run takes 5 ticks (3.0 seconds) for 10 tiles
- Each tick shows x-coordinate increasing by 2
- Run energy decreases each tick

**Verification:**
- Confirm 2 tiles/tick movement rate
- Confirm run energy drain matches formula: floor((67 + weight) * (300 - agility_level) / 300)
- ScapeAPI-AI run movement must match

**ScapeAPI Equivalent:**
```
run
pos
e
e
e
e
e
pos
energy
```

---

### TEST-0104: Weapon Attack Speed (4-tick Scimitar)
**Category:** Combat Timing
**ScapeAPI Command:** `attack` with scimitar equipped
**Location:** Lumbridge cows or chickens
**Requirements:** Any scimitar equipped

**Steps:**
1. Equip a scimitar (any tier)
2. Attack a cow
3. Let auto-attack proceed for 10+ hits
4. Record all hitsplat ticks

**Expected Tick Data:**
- Hitsplats appear every 4 ticks (2.4 seconds apart)
- First hit may be immediate (tick 0) or delayed by up to weapon speed
- Attack animation plays on the attack tick
- XP drop appears on the same tick as the hitsplat

**Verification:**
- Measure tick gap between consecutive hitsplats -- must be exactly 4
- ScapeAPI-AI scimitar attack speed must be 4 ticks

**ScapeAPI Equivalent:**
```
equip rune scimitar
attack cow
# Wait for multiple attacks
combat
# Verify attack speed shows 4 ticks
```

---

### TEST-0105: Weapon Attack Speed (5-tick Longsword)
**Category:** Combat Timing
**ScapeAPI Command:** `attack` with longsword equipped
**Location:** Lumbridge cows
**Requirements:** Any longsword equipped

**Steps:**
1. Equip a longsword (any tier)
2. Attack a cow
3. Let auto-attack proceed for 10+ hits
4. Record all hitsplat ticks

**Expected Tick Data:**
- Hitsplats appear every 5 ticks (3.0 seconds apart)
- Attack animation plays on the attack tick
- XP drop on the same tick as the hitsplat

**Verification:**
- Tick gap between consecutive hitsplats must be exactly 5
- Compare with TEST-0104 to confirm weapon speed differentiation

**ScapeAPI Equivalent:**
```
equip rune longsword
attack cow
combat
# Verify attack speed shows 5 ticks
```

---

### TEST-0106: Eat Delay (Food Consumption Tick Cost)
**Category:** Combat Timing
**ScapeAPI Command:** `eat lobster`
**Location:** In combat with a cow
**Requirements:** Lobsters in inventory, any weapon

**Steps:**
1. Attack a cow with a scimitar (4-tick weapon)
2. Eat a lobster mid-combat
3. Record the tick of eating and the tick of the next auto-attack

**Expected Tick Data:**
- Eating animation plays on the eat tick
- Eating adds 3 ticks to the next attack timer
- Inventory shows lobster removed on the eat tick
- HP increases by 12 on the eat tick
- Next hitsplat delayed by 3 ticks from the eat

**Verification:**
- Measure delay between eat tick and next attack tick
- Eating resets the attack timer: next attack at eat_tick + 3 ticks (minimum)
- ScapeAPI-AI eat delay must match

**ScapeAPI Equivalent:**
```
attack cow
eat lobster
hp
# Verify HP increased by 12
# Verify next attack is delayed
```

---

### TEST-0107: Potion Drink Delay
**Category:** Combat Timing
**ScapeAPI Command:** `drink super attack`
**Location:** In combat with a cow
**Requirements:** Super attack potion, any weapon

**Steps:**
1. Attack a cow with a scimitar
2. Drink a super attack potion mid-combat
3. Record the tick of drinking and the tick of the next auto-attack

**Expected Tick Data:**
- Drinking animation plays on the drink tick
- Drinking adds 3 ticks to the next attack timer
- Potion dose decremented in inventory on the drink tick
- Attack level boosted on the drink tick
- Next auto-attack delayed by 3 ticks

**Verification:**
- Potion delay matches eat delay (3 ticks)
- Attack boost value matches formula: floor(base_level * 0.15) + 5
- ScapeAPI-AI potion effects must apply on the drink tick

**ScapeAPI Equivalent:**
```
attack cow
drink super attack
skills
# Verify attack level is boosted
```

---

### TEST-0108: Combo Eating (Food + Karambwan)
**Category:** Combat Timing
**ScapeAPI Command:** `eat shark` then `eat karambwan`
**Location:** In combat
**Requirements:** Sharks and karambwans in inventory

**Steps:**
1. Attack a monster
2. Eat a shark
3. Immediately eat a karambwan on the same tick
4. Record HP changes and tick timing

**Expected Tick Data:**
- Shark heals 20 HP on tick T
- Karambwan heals 18 HP on tick T (same tick)
- Total healing: 38 HP in one tick
- Only 3-tick delay applied (not 6)
- Both items removed from inventory on tick T

**Verification:**
- Both food items consumed in a single tick
- HP increase equals sum of both heals
- Attack timer only delayed by 3 ticks total, not 3+3

**ScapeAPI Equivalent:**
```
eat shark
eat karambwan
hp
# Verify HP increased by 38
```

---

### TEST-0109: Tick Manipulation (3-Tick Fishing)
**Category:** Tick Manipulation
**ScapeAPI Command:** `fish`
**Location:** Barbarian Village fishing spot
**Requirements:** 20+ Fishing, fly fishing rod, feathers, knife, logs (teak or better)

**Steps:**
1. Start fishing at a fly fishing spot (normal = 5-tick action)
2. After 2 ticks, use a knife on a log to initiate a 3-tick delay
3. Observe that the fishing roll happens on tick 3 instead of tick 5
4. Repeat for 50+ attempts

**Expected Tick Data:**
- Normal fishing: success roll every 5 ticks
- With manipulation: success roll every 3 ticks
- Knife-on-log animation starts on tick 2
- Fishing roll resolves on tick 3
- XP drop appears on tick 3 when successful
- Fish appears in inventory on tick 3

**Verification:**
- Compare XP/hour between normal (5-tick) and manipulated (3-tick)
- Manipulated rate should be approximately 5/3 = 1.67x faster
- ScapeAPI-AI must support tick manipulation if enabled

**ScapeAPI Equivalent:**
```
fish
# With tick manipulation enabled in server config
# Action rate should be 3 ticks instead of 5
```

---

### TEST-0110: Tick Manipulation (2-Tick Woodcutting)
**Category:** Tick Manipulation
**ScapeAPI Command:** `chop`
**Location:** Any tree with an aggressive NPC nearby
**Requirements:** 15+ Woodcutting, axe, knife, logs

**Steps:**
1. Stand near a tree with aggressive NPCs (e.g., Fossil Island mushroom trees near aggressive monsters)
2. Chop the tree (normal = 4-tick action)
3. Use a knife on teak logs every 2 ticks
4. Allow the flinch mechanic from NPC aggro to reset the timer
5. Observe that woodcutting rolls happen every 2 ticks

**Expected Tick Data:**
- Normal woodcutting: roll every 4 ticks
- With manipulation: roll every 2 ticks
- NPC aggro hit appears periodically
- Woodcutting XP drops every 2 ticks on success
- Log appears in inventory on the success tick

**Verification:**
- Confirm 2-tick rate vs 4-tick normal
- Rate should be approximately 2x faster
- ScapeAPI-AI must model flinch manipulation if enabled

**ScapeAPI Equivalent:**
```
chop
# With flinch manipulation enabled
# Action rate should be 2 ticks instead of 4
```

---

### TEST-0111: Action Queue Depth
**Category:** Action Queue
**ScapeAPI Command:** Multiple commands in sequence
**Location:** Any area
**Requirements:** None

**Steps:**
1. Queue multiple actions in rapid succession: click to walk, then click to attack, then click to pick up an item
2. Observe which action takes priority
3. Record the tick each action resolves

**Expected Tick Data:**
- Last input wins: the most recent click overrides the previous
- Walking is interrupted by attack command
- Attack command overrides the walk destination
- Only one action processes per tick

**Verification:**
- Confirm last-input-wins queue behavior
- Only the final queued action should execute
- ScapeAPI-AI action queue must match OSRS priority

**ScapeAPI Equivalent:**
```
w
attack goblin
# Walking should be cancelled, attack begins
```

---

### TEST-0112: Tick Processing Priority (Movement Before Combat)
**Category:** Processing Order
**ScapeAPI Command:** `attack` while moving
**Location:** Open area with a monster
**Requirements:** Any weapon, nearby monster

**Steps:**
1. Click to walk to a tile adjacent to a monster
2. On the same tick, click to attack the monster
3. Observe whether movement processes before the attack

**Expected Tick Data:**
- Movement resolves first (player moves to the tile)
- Then combat hit calculation occurs
- Player ends up on the destination tile AND lands an attack on the same tick (if in range)

**Verification:**
- Movement processes before combat on the same tick
- This matches OSRS tick processing order: movement (priority 2) before combat (priority 3)

**ScapeAPI Equivalent:**
```
goto 3200 3200
attack goblin
pos
# Player should be at destination AND attacking
```

---

### TEST-0113: Special Attack Energy Regeneration Rate
**Category:** Cooldown Timing
**ScapeAPI Command:** `combat` (check spec energy)
**Location:** Any area
**Requirements:** Any special attack weapon

**Steps:**
1. Use a special attack to drain energy to 0%
2. Stand still and record spec energy per tick
3. Wait until spec energy reaches 100%

**Expected Tick Data:**
- Special attack energy regenerates 10% every 50 ticks (30 seconds)
- Starting from 0%, full regen takes 500 ticks (5 minutes)
- Energy increases in discrete 10% jumps, not gradually

**Verification:**
- Confirm 10% per 50 ticks regen rate
- ScapeAPI-AI spec energy regen must match

**ScapeAPI Equivalent:**
```
combat
# Check special attack energy
# Wait 30 seconds
combat
# Energy should be 10% higher
```

---

### TEST-0114: Stat Boost Decay Rate
**Category:** Cooldown Timing
**ScapeAPI Command:** `skills`
**Location:** Any area
**Requirements:** Super strength potion

**Steps:**
1. Check base strength level
2. Drink a super strength potion
3. Record boosted level
4. Track the level every tick until it decays back to base

**Expected Tick Data:**
- Boosted stat decays by 1 level every 100 ticks (60 seconds)
- Super strength boost: floor(base * 0.15) + 5
- At 99 strength: boost to 118 (boost of 19)
- Full decay takes 19 * 100 = 1900 ticks (19 minutes)

**Verification:**
- Confirm 1 level decay per 100 ticks
- Confirm boost amount matches formula
- ScapeAPI-AI stat decay must use same interval

**ScapeAPI Equivalent:**
```
skills
drink super strength
skills
# Wait 60 seconds
skills
# Strength should have decayed by 1
```

---

### TEST-0115: Prayer Flicking (Free Prayer Usage)
**Category:** Combat Timing
**ScapeAPI Command:** `pray`
**Location:** In combat with any monster
**Requirements:** 43+ Prayer (for protection prayers), prayer points available

**Steps:**
1. Activate Protect from Melee
2. On the same tick, deactivate it
3. Observe that the prayer effect applied for that tick but no prayer points were drained
4. Repeat for 20 ticks

**Expected Tick Data:**
- Prayer activates and deactivates within the same tick
- Protection effect applies on the activation tick
- No prayer drain occurs because the prayer was off at the drain check
- Monster damage is reduced/blocked on the activation tick

**Verification:**
- Prayer points remain constant despite protection being active each tick
- Damage is blocked/reduced each tick the prayer is flicked
- ScapeAPI-AI must model prayer flicking if enabled

**ScapeAPI Equivalent:**
```
pray protect from melee
# Flick off same tick
pray protect from melee
# Verify prayer points unchanged
```

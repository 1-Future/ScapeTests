# Transportation Tests

## Overview
OSRS has multiple transportation methods: walking/running, teleport spells, fairy rings, spirit trees, boats, minecarts, agility shortcuts, and equipment teleports. This file tests each method's mechanics, costs, and timing.

## Prerequisites
- Various Magic levels for teleport spells
- Fairy ring access (A Fairy Tale Part II started)
- Spirit tree access (Tree Gnome Village quest)
- Teleport jewelry (ring of dueling, games necklace)
- Runes for teleport spells

---

## Tests

### TEST-2901: Standard Teleport Spell Timing
**Category:** Teleport Spells
**ScapeAPI Command:** `teleport varrock`
**Location:** Any area below wilderness 20
**Requirements:** 25 Magic, 1 law + 3 air + 1 fire rune
**Steps:**
1. Cast Varrock Teleport, record cast time (5 ticks)
2. Record rune consumption on cast tick
3. Record arrival coordinates
**Expected Tick Data:**
- Cast delay: 5 ticks (3 seconds)
- Runes consumed on cast tick
- Arrival at Varrock square
- Can be interrupted by combat/movement during cast
**Verification:**
- 5-tick cast, correct runes, correct destination
**ScapeAPI Equivalent:**
```
teleport varrock
pos
# Varrock center coordinates
```

### TEST-2902: Jewelry Teleport (Instant)
**Category:** Item Teleports
**ScapeAPI Command:** `teleport`
**Location:** Any area
**Requirements:** Ring of dueling (charged)
**Steps:**
1. Rub ring of dueling
2. Select destination (Duel Arena, Castle Wars, Ferox Enclave)
3. Record teleport timing
**Expected Tick Data:**
- Jewelry teleport: 3 ticks (faster than spell)
- 1 charge consumed per use
- Ring crumbles when last charge used
- No rune cost
**Verification:**
- 3-tick teleport, charge consumed
**ScapeAPI Equivalent:**
```
teleport duel arena
pos
# At Duel Arena
```

### TEST-2903: Fairy Ring Network
**Category:** Fairy Rings
**ScapeAPI Command:** `teleport [code]`
**Location:** Any fairy ring
**Requirements:** Dramen/lunar staff, quest started
**Steps:**
1. Use fairy ring, enter code CKR
2. Record travel time (3-4 ticks)
3. Record destination coordinates
**Expected Tick Data:**
- Code entry via interface
- Travel: 3-4 ticks
- No cost (free teleport)
- Staff required unless quest fully complete
**Verification:**
- Correct destination for code
- Free travel
**ScapeAPI Equivalent:**
```
teleport ckr
pos
# South of Tai Bwo Wannai
```

### TEST-2904: Spirit Tree Network
**Category:** Spirit Trees
**ScapeAPI Command:** `teleport`
**Location:** Grand Exchange spirit tree
**Requirements:** Tree Gnome Village quest
**Steps:**
1. Use spirit tree at Grand Exchange
2. Select destination
3. Record travel time
**Expected Tick Data:**
- Travel: 3-4 ticks
- Free (no cost)
- Network grows as player plants more trees
- POH spirit tree can be added
**Verification:**
- Correct destination, free travel
**ScapeAPI Equivalent:**
```
teleport gnome stronghold
pos
```

### TEST-2905: Home Teleport Cast Time
**Category:** Free Teleport
**ScapeAPI Command:** `teleport lumbridge`
**Location:** Anywhere
**Requirements:** None
**Steps:**
1. Cast Home Teleport (no runes needed)
2. Record cast time (~16 ticks / 10 seconds)
3. Verify interruptible
**Expected Tick Data:**
- ~16 tick cast time (much slower than normal teleports)
- Free (no runes)
- Interruptible by combat, movement, or taking damage
- Cooldown: 30 minutes (can be reset)
**Verification:**
- Long cast time, free, interruptible
**ScapeAPI Equivalent:**
```
teleport lumbridge
# Takes ~10 seconds
pos
# Lumbridge spawn
```

### TEST-2906: Wilderness Teleport Restriction
**Category:** Teleport Rules
**ScapeAPI Command:** `teleport`
**Location:** Wilderness above level 20
**Requirements:** Any teleport method
**Steps:**
1. Go to wilderness level 21
2. Attempt any standard teleport
3. Record failure message
4. Try amulet of glory (works up to level 30)
**Expected Tick Data:**
- Standard teleports blocked above wilderness 20
- "You can't teleport above level 20 Wilderness"
- Glory teleport works up to level 30
- Above 30: no teleports work at all
- Teleblock spell blocks all teleports for 5 minutes
**Verification:**
- Level 20 cutoff for standard teleports
- Level 30 cutoff for special teleports
**ScapeAPI Equivalent:**
```
# At wilderness level 25:
teleport varrock
# Error: blocked above level 20
# Amulet of glory: works up to 30
```

### TEST-2907: Boat/Charter Ship Travel
**Category:** Boat Travel
**ScapeAPI Command:** N/A
**Location:** Port Sarim charter ship
**Requirements:** Coins
**Steps:**
1. Talk to charter ship NPC
2. Select destination and pay fee
3. Record travel time (instant or short animation)
**Expected Tick Data:**
- Charter fee varies by destination
- Travel is near-instant (loading screen)
- Available destinations shown in interface
- Some routes require quest completion
**Verification:**
- Correct fee charged
- Instant arrival at destination
**ScapeAPI Equivalent:**
```
# Pay charter fee
# Arrive at destination
pos
```

### TEST-2908: Minecart Travel
**Category:** Rail Travel
**ScapeAPI Command:** N/A
**Location:** Dwarven Mine, Keldagrim
**Requirements:** Varies by network
**Steps:**
1. Use minecart station
2. Select destination
3. Record travel time
**Expected Tick Data:**
- Minecart travel: short animation (5-10 ticks)
- Free or small fee depending on network
- Limited destinations
- Some require quest completion
**Verification:**
- Correct destinations available
- Travel time consistent
**ScapeAPI Equivalent:**
```
# Use minecart
# Short travel to destination
pos
```

### TEST-2909: Teleport Tablet
**Category:** Item Teleports
**ScapeAPI Command:** `teleport`
**Location:** Any area
**Requirements:** Teleport tablet (e.g., Varrock teleport tablet)
**Steps:**
1. Break teleport tablet
2. Record teleport timing (1-2 ticks faster than spell)
3. Verify tablet consumed
**Expected Tick Data:**
- Tablet break: 3-4 tick teleport (faster than spell casting)
- Tablet consumed on use (1 use per tablet)
- No rune cost (cost was in making the tablet)
- Same destinations as spell teleports
**Verification:**
- Faster than spell, tablet consumed
**ScapeAPI Equivalent:**
```
# Use teleport tablet
teleport varrock
# Tablet consumed, arrives at Varrock
```

### TEST-2910: Canoe Travel
**Category:** Water Travel
**ScapeAPI Command:** N/A
**Location:** Canoe stations along River Lum
**Requirements:** Woodcutting level for canoe type
**Steps:**
1. Chop a canoe (Woodcutting determines type)
2. Select destination along the river
3. Travel to destination
**Expected Tick Data:**
- Log canoe (12 WC): limited destinations
- Dugout (27 WC): more destinations
- Stable dugout (42 WC): most destinations
- Waka (57 WC): can reach wilderness
- Travel: 3-5 tick animation
**Verification:**
- Canoe type determines available destinations
- Woodcutting level requirement enforced
**ScapeAPI Equivalent:**
```
# Build canoe
# Travel to destination
pos
```

### TEST-2911: POH Teleport (House Teleport)
**Category:** Construction
**ScapeAPI Command:** `teleport house`
**Location:** Any area
**Requirements:** 40 Magic, 1 law + 1 air + 1 earth rune
**Steps:**
1. Cast House Teleport
2. Arrive at POH portal
3. Enter house
**Expected Tick Data:**
- House teleport: 5 ticks (standard spell)
- Arrives at house portal location
- Can redirect to different house locations (Rimmington, Taverly, etc.)
- House tabs: pre-made tablets for house teleport
**Verification:**
- Arrives at correct house portal
- House portal location based on settings
**ScapeAPI Equivalent:**
```
teleport house
pos
# At house portal location
house
# Enter house
```

### TEST-2912: Agility Shortcut Travel
**Category:** Shortcuts
**ScapeAPI Command:** N/A
**Location:** Various shortcuts
**Requirements:** Agility levels
**Steps:**
1. Use an agility shortcut (e.g., Taverly dungeon pipe, 70 Agility)
2. Record travel time (2-4 ticks)
3. Record position change (shortcut to other side)
**Expected Tick Data:**
- Shortcut animation: 2-4 ticks
- Position changes to other side of obstacle
- Level requirement strict (no boosts for most)
- Some shortcuts require items (rope, axe)
**Verification:**
- Level requirement enforced
- Position changes correctly
- Saves significant walking distance
**ScapeAPI Equivalent:**
```
# Use agility shortcut
pos
# Arrived on other side
```

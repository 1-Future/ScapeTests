# NPC Tests

## Overview
Non-player characters populate the world providing services, dialogue, quests, and shops. NPCs have spawn points, wander ranges, and interaction mechanics. This file tests NPC spawning, wandering behavior, dialogue systems, and service interactions.

## Prerequisites
- Access to various NPC types (shopkeepers, bankers, quest NPCs, skill tutors)
- No specific stats required for basic NPC tests

---

## Tests

### TEST-2001: NPC Spawn Location
**Category:** Spawning
**ScapeAPI Command:** `nearby`
**Location:** Lumbridge (Bob's Axes)
**Requirements:** None

**Steps:**
1. Note Bob's exact tile position
2. Log out and back in
3. Verify Bob is at the same position
4. Hop worlds, verify position

**Expected Tick Data:**
- NPCs spawn at fixed coordinates defined in world data
- Spawn is consistent across logouts and world hops
- NPC appears at spawn point when chunk loads
- Multiple NPCs can share the same spawn area

**Verification:**
- Bob's position is always the same
- Spawn coordinates are deterministic
- NPC is present when area loads

**ScapeAPI Equivalent:**
```
nearby
# Bob at fixed coordinates
# Same position every login
```

---

### TEST-2002: NPC Wander Range
**Category:** Movement
**ScapeAPI Command:** `nearby`
**Location:** Lumbridge (guards, chickens)
**Requirements:** None

**Steps:**
1. Observe a wandering NPC (e.g., Lumbridge guard)
2. Record its position every 10 ticks for 200 ticks
3. Calculate maximum distance from spawn

**Expected Tick Data:**
- NPCs wander within a defined radius of their spawn point
- Movement: random direction, 1 tile per tick (walking)
- Wander range: typically 3-5 tiles from spawn
- NPCs stop wandering when engaged in combat or dialogue
- NPCs return to spawn area over time if displaced

**Verification:**
- NPC stays within wander radius
- Movement is 1 tile per tick (walking speed)
- Returns to spawn area after interaction ends

**ScapeAPI Equivalent:**
```
nearby
# NPC position tracked
# Wanders within radius of spawn
```

---

### TEST-2003: NPC Dialogue Interaction
**Category:** Dialogue
**ScapeAPI Command:** N/A (dialogue system)
**Location:** Any NPC with dialogue (e.g., Duke Horacio)
**Requirements:** None

**Steps:**
1. Talk to an NPC with dialogue
2. Record dialogue options
3. Select different options and record responses
4. Record tick timing of dialogue

**Expected Tick Data:**
- Dialogue opens on the talk tick
- Text appears in the chatbox/dialogue window
- Options presented as clickable choices
- Each option leads to a different branch
- Dialogue can be multi-page (click to advance)
- Some dialogues check quest state and respond differently

**Verification:**
- Correct dialogue text displayed
- Options branch correctly
- Quest-state-dependent dialogue changes after quest progress

**ScapeAPI Equivalent:**
```
# Talk to NPC
# Dialogue system with options
say hello
# NPC responds based on context
```

---

### TEST-2004: Banker NPC Interaction
**Category:** Services
**ScapeAPI Command:** `bank`
**Location:** Any bank
**Requirements:** None

**Steps:**
1. Click on a banker NPC
2. Bank interface opens
3. Record interaction tick timing

**Expected Tick Data:**
- Left-click banker: opens bank interface (1-2 ticks)
- Right-click options: Bank, Collect, Talk-to
- Bank booths also provide banking service
- Bank chest: same function, different object type
- Must be adjacent to banker/booth

**Verification:**
- Bank opens within 1-2 ticks of clicking
- All bank functionality available via banker
- Distance check: must be adjacent

**ScapeAPI Equivalent:**
```
bank
# Interface opens
# Full bank access
```

---

### TEST-2005: Skill Tutor NPC
**Category:** Services
**ScapeAPI Command:** N/A
**Location:** Various skill tutors (Lumbridge tutors)
**Requirements:** None

**Steps:**
1. Talk to a skill tutor
2. Record available actions (teach, supplies, info)
3. Purchase supplies if available

**Expected Tick Data:**
- Tutors provide skill information and sometimes free supplies
- Some tutors sell basic equipment
- Dialogue explains skill mechanics
- Tutorial Island tutors are special (one-time interaction)

**Verification:**
- Tutor provides correct skill information
- Supplies available at expected prices
- Tutorial interactions work correctly

**ScapeAPI Equivalent:**
```
# Talk to skill tutor
# Receive information or supplies
```

---

### TEST-2006: NPC Right-Click Options
**Category:** Interaction
**ScapeAPI Command:** N/A
**Location:** Various NPCs
**Requirements:** None

**Steps:**
1. Right-click a banker: Bank, Collect, Talk-to
2. Right-click a shopkeeper: Trade, Talk-to
3. Right-click a monster: Attack, Examine
4. Right-click a quest NPC: Talk-to

**Expected Tick Data:**
- Each NPC type has specific right-click options
- Left-click default varies by NPC type (banker = Bank, monster = Attack)
- Options determined by NPC definition in game data
- Some options only appear after quest completion

**Verification:**
- Correct options for each NPC type
- Default left-click action is correct
- Quest-dependent options appear/disappear

**ScapeAPI Equivalent:**
```
nearby
# Shows NPCs and their available interactions
```

---

### TEST-2007: NPC Respawn After Kill
**Category:** Respawning
**ScapeAPI Command:** `nearby`
**Location:** Lumbridge cows
**Requirements:** Ability to kill a cow

**Steps:**
1. Kill a cow
2. Record the death tick
3. Wait and record the tick the cow respawns
4. Calculate respawn time

**Expected Tick Data:**
- Cow respawn: approximately 25 ticks (15 seconds)
- NPC respawns at its spawn point (not death location)
- Some NPCs have longer respawn (bosses: 60-600+ ticks)
- Respawn timer starts on death tick
- New NPC has full HP

**Verification:**
- Respawn time consistent for the NPC type
- Respawns at spawn point, not death location
- Full HP on respawn

**ScapeAPI Equivalent:**
```
attack cow
# Kill cow
# Wait 25 ticks
nearby
# Cow respawned at spawn point
```

---

### TEST-2008: NPC Aggression Range
**Category:** Aggression
**ScapeAPI Command:** `nearby`
**Location:** Barbarian Village (barbarians)
**Requirements:** Low combat level relative to NPCs

**Steps:**
1. Approach an aggressive NPC
2. Record the distance at which it attacks you
3. Record combat level comparison

**Expected Tick Data:**
- Aggro range: typically 1-3 tiles from NPC
- NPCs aggro if player combat level <= NPC level * 2
- After 10-20 minutes in an area: NPCs stop being aggressive (tolerance timer)
- Re-aggro by leaving the area and returning
- Wilderness: aggro timer does not apply

**Verification:**
- Aggro range matches NPC definition
- Combat level comparison correct
- Tolerance timer stops aggression after 10-20 minutes

**ScapeAPI Equivalent:**
```
nearby
# Aggressive NPCs attack automatically
# Stop being aggressive after ~15 minutes
```

---

### TEST-2009: NPC Tolerance Timer
**Category:** Aggression
**ScapeAPI Command:** `nearby`
**Location:** Any area with aggressive NPCs
**Requirements:** Combat level below NPC double level

**Steps:**
1. Enter an area with aggressive NPCs
2. Record when they first attack
3. Stay in the area for 15 minutes
4. Record when they stop attacking
5. Leave the area, re-enter, verify they attack again

**Expected Tick Data:**
- Tolerance timer: ~15 minutes (1500 ticks) in the same area
- After tolerance: NPCs ignore the player
- Leaving the NPC's loaded area and returning resets tolerance
- Hopping worlds also resets tolerance
- Does NOT apply in wilderness

**Verification:**
- NPCs stop aggression after ~1500 ticks
- Leaving and re-entering resets timer
- World hop resets timer

**ScapeAPI Equivalent:**
```
# Enter area with aggressive NPCs
# After 15 minutes: NPCs stop attacking
# Leave and re-enter: aggression resets
```

---

### TEST-2010: NPC Examine Text
**Category:** Information
**ScapeAPI Command:** N/A
**Location:** Various NPCs
**Requirements:** None

**Steps:**
1. Right-click and examine various NPCs
2. Record examine text
3. Note combat level display

**Expected Tick Data:**
- Every NPC has examine text
- Combat NPCs show combat level
- Non-combat NPCs show no combat level
- Examine text is flavor text (not mechanically relevant)
- Examine action is instant (client-side)

**Verification:**
- Correct examine text per NPC
- Combat level displayed for attackable NPCs
- No combat level for non-combat NPCs

**ScapeAPI Equivalent:**
```
nearby
# Shows NPC names and combat levels
# Examine provides flavor text
```

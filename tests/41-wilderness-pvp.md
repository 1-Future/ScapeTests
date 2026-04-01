# Wilderness and PvP Tests

## Overview
The Wilderness is a progressive danger zone where PvP combat is always active. Deeper wilderness means wider combat brackets, restricted teleports, and higher risk/reward. This file tests skull mechanics, combat brackets, loot rules, and PvP-specific mechanics.

## Prerequisites
- PvP-ready combat stats and gear
- Expendable items for risk testing
- Knowledge of wilderness geography
- A willing PvP partner for some tests

---

## Tests

### TEST-4101: Wilderness Level Display
**Category:** Area Info
**ScapeAPI Command:** `pos`
**Location:** Wilderness (various depths)
**Requirements:** None
**Steps:**
1. Cross the wilderness ditch
2. Record wilderness level at various depths
3. Walk north and observe level increasing
**Expected Tick Data:**
- Level increases by 1 per tile row north of the ditch
- Level 1 at first row, level 56 at deepest
- Displayed on screen overlay at all times
- Combat bracket = player_level +/- wilderness_level
**Verification:**
- Level increments correctly
- Display updates in real time
**ScapeAPI Equivalent:**
```
pos
# Wilderness level based on y-coordinate
# Level 1 at ditch, increasing northward
```

### TEST-4102: Combat Bracket Calculation
**Category:** PvP Rules
**ScapeAPI Command:** `combat`
**Location:** Wilderness level 10
**Requirements:** None
**Steps:**
1. Check combat level (e.g., 100)
2. At wilderness level 10: can attack levels 90-110
3. At wilderness level 30: can attack levels 70-130
4. Verify you can/cannot attack players outside bracket
**Expected Tick Data:**
- Bracket: combat_level +/- wilderness_level
- At level 100, wilderness 10: attack range 90-110
- Cannot attack players outside the bracket
- "This player's combat level is not within range"
**Verification:**
- Bracket formula correct
- Cannot attack outside bracket
**ScapeAPI Equivalent:**
```
combat
# Level 100
# Wilderness level 10: can attack 90-110
# Wilderness level 30: can attack 70-130
```

### TEST-4103: Skull on First Attack
**Category:** Skull System
**ScapeAPI Command:** `attack`
**Location:** Wilderness
**Requirements:** Another player
**Steps:**
1. Attack another player first
2. Record skull appearing above head
3. Record skull timer (20 minutes)
**Expected Tick Data:**
- Skull icon appears above head on attack tick
- Timer: 20 minutes (2000 ticks)
- Timer resets each time you attack someone new
- Skulled: keep 0 items on death (1 with Protect Item)
- Unskulled: keep 3 items (4 with Protect Item)
**Verification:**
- Skull appears on first attack
- 20-minute timer with reset on new attacks
**ScapeAPI Equivalent:**
```
attack player
# Skull applied
# 20-minute timer
# Keep 0 items on death (skulled)
```

### TEST-4104: Retaliating Without Skull
**Category:** Skull System
**ScapeAPI Command:** `attack`
**Location:** Wilderness
**Requirements:** Being attacked by another player
**Steps:**
1. Wait to be attacked by another player
2. Fight back
3. Verify NO skull applied
**Expected Tick Data:**
- Retaliating against your attacker: NO skull
- You remain unskulled (keep 3 items on death)
- Only the initial aggressor gets skulled
- If you attack a DIFFERENT player: you get skulled
**Verification:**
- Retaliation does not skull
- Only initiating combat skulls
**ScapeAPI Equivalent:**
```
# Attacked by player
attack player
# Retaliating: NO skull
# Still keep 3 items on death
```

### TEST-4105: Teleblock Spell
**Category:** PvP Mechanics
**ScapeAPI Command:** N/A
**Location:** Wilderness
**Requirements:** 85 Magic, teleblock runes
**Steps:**
1. Cast Teleblock on another player
2. Record duration (5 minutes / 500 ticks)
3. Verify they cannot teleport
**Expected Tick Data:**
- Teleblock duration: 5 minutes (500 ticks) full
- If target has Protect from Magic: 2.5 minutes (250 ticks)
- Prevents ALL teleportation methods
- "A teleblock spell has been cast on you!"
- Cannot enter safe zones while teleblocked
**Verification:**
- Duration correct (full or halved)
- All teleports blocked
**ScapeAPI Equivalent:**
```
# Cast Teleblock
# Target cannot teleport for 5 minutes
# Half duration if protect from magic active
```

### TEST-4106: Wilderness Teleport Restriction (Level 20/30)
**Category:** Teleport Rules
**ScapeAPI Command:** `teleport`
**Location:** Wilderness levels 20, 21, 30, 31
**Requirements:** Teleport runes/items
**Steps:**
1. At wilderness 20: standard teleport works
2. At wilderness 21: standard teleport blocked
3. At wilderness 30: glory teleport works
4. At wilderness 31: glory teleport blocked
**Expected Tick Data:**
- Standard teleports: blocked above level 20
- Special teleports (glory): blocked above level 30
- Above 30: must run south or log out to escape
- "You can't teleport above level 20 Wilderness"
**Verification:**
- Level 20 cutoff for standard
- Level 30 cutoff for special items
**ScapeAPI Equivalent:**
```
# At level 21:
teleport varrock
# Error: blocked above level 20
```

### TEST-4107: PvP Protection Prayer Reduction
**Category:** PvP Combat
**ScapeAPI Command:** `pray`
**Location:** Wilderness PvP
**Requirements:** Protection prayers, PvP partner
**Steps:**
1. Activate Protect from Melee in PvP
2. Get hit by another player's melee attack
3. Record damage reduction
**Expected Tick Data:**
- PvP protection: 40% damage reduction (NOT 100% like PvM)
- A max hit of 50 becomes max 30 with protection
- Protection prayers still useful but not total immunity
- Correct prayer must match attack style
**Verification:**
- Damage reduced by exactly 40%
- Not full immunity like PvM
**ScapeAPI Equivalent:**
```
pray protect from melee
# PvP hit reduced by 40% (not 100%)
```

### TEST-4108: PJ Timer (Pile-Jump Protection)
**Category:** PvP Rules
**ScapeAPI Command:** N/A
**Location:** Wilderness (singles)
**Requirements:** PvP scenario
**Steps:**
1. Finish a PvP fight (kill opponent or they teleport)
2. Record PJ timer activation
3. Third player tries to attack you during timer
4. Verify attack is blocked
**Expected Tick Data:**
- PJ timer: ~11 ticks after combat ends
- During timer: no new player can attack you
- Prevents "pile jumping" (third party joining fight)
- Only applies in single combat zones
- Does not apply in multi-combat
**Verification:**
- Timer prevents third-party attacks
- Duration is ~11 ticks
- Only in single combat zones
**ScapeAPI Equivalent:**
```
# After PvP fight ends:
# 11-tick PJ timer
# Cannot be attacked by new players during timer
```

### TEST-4109: Smite Draining Prayer to 0
**Category:** PvP Mechanics
**ScapeAPI Command:** `pray smite`
**Location:** PvP scenario
**Requirements:** 52 Prayer
**Steps:**
1. Activate Smite prayer
2. Attack opponent
3. Drain their prayer to 0
4. Kill them (they lose Protect Item)
**Expected Tick Data:**
- Smite drains 1 prayer per 4 damage dealt
- If opponent drops to 0 prayer: Protect Item deactivates
- Without Protect Item: keep 0 items if skulled, 3 if unskulled
- Smite is the key to making opponents risk extra items
**Verification:**
- Prayer drain = floor(damage / 4) per hit
- At 0 prayer: Protect Item off
- One additional item drops
**ScapeAPI Equivalent:**
```
pray smite
attack player
# Drain their prayer by floor(damage / 4) per hit
# At 0 prayer: they lose Protect Item
```

### TEST-4110: Loot on PvP Kill
**Category:** Loot
**ScapeAPI Command:** `pickup`
**Location:** Wilderness
**Requirements:** PvP kill
**Steps:**
1. Kill another player
2. Record items dropped
3. Pick up loot
**Expected Tick Data:**
- Skulled victim: all items dropped
- Unskulled victim: drops all except 3 most valuable (4 with Protect Item)
- Untradeables: convert to coins for the killer
- Items appear on ground at death tile
- Loot key option: all items in one key
**Verification:**
- Correct items dropped based on skull status
- Untradeables converted to coins
- Items on correct tile
**ScapeAPI Equivalent:**
```
# Kill player
pickup items
# Items based on skull status
```

### TEST-4111: Multi-Combat Zone PvP
**Category:** Area Rules
**ScapeAPI Command:** `attack`
**Location:** Multi-combat wilderness areas (Lava Dragon Isle)
**Requirements:** Multiple players
**Steps:**
1. Enter multi-combat zone
2. Multiple players attack same target
3. All hit simultaneously
**Expected Tick Data:**
- Multi-combat: unlimited attackers per target
- Teams can pile a single player
- No PJ timer in multi
- Crossed swords icon indicates multi-combat
- Much more dangerous for solo players
**Verification:**
- Multiple simultaneous attackers allowed
- No PJ timer
- Multi icon displayed
**ScapeAPI Equivalent:**
```
# Multi-combat zone
# Multiple players can attack same target
# No PJ timer
```

### TEST-4112: Skull Prevention Toggle
**Category:** Safety
**ScapeAPI Command:** N/A
**Location:** Settings
**Requirements:** None
**Steps:**
1. Enable "Skull Prevention" in settings
2. Try to attack another player in wilderness
3. Verify attack is blocked (prevents accidental skulling)
**Expected Tick Data:**
- Skull prevention: blocks YOU from attacking players
- "You have skull prevention enabled"
- Cannot left-click attack other players
- Protects against skull tricks (luring into attacking wrong player)
- Can still retaliate if attacked first
**Verification:**
- Attack blocked with prevention on
- Retaliation still works
- Prevents accidental skulling
**ScapeAPI Equivalent:**
```
# Skull prevention enabled
attack player
# Blocked: "Skull prevention is enabled"
# Can still retaliate if attacked
```

# Equipment Tests

## Overview
Equipment occupies 11 worn slots and provides combat bonuses, skilling bonuses, weight modifications, and special effects. Items have level requirements, quest requirements, and style classifications. This file tests equipping, stat bonuses, requirements enforcement, and set bonuses.

## Prerequisites
- Various equipment tiers (bronze through rune, dragon, barrows)
- Multiple combat styles worth of gear
- Quest-locked items available for testing

---

## Tests

### TEST-1601: Equipment Stat Bonuses Application
**Category:** Stat Bonuses
**ScapeAPI Command:** `equipment`
**Location:** Any area
**Requirements:** Rune scimitar, rune platebody

**Steps:**
1. Unequip all items, check combat bonuses (all 0)
2. Equip rune scimitar: +45 slash attack, +44 strength
3. Equip rune platebody: +80 stab def, +82 slash def, +72 crush def, -30 magic attack, -10 ranged attack
4. Verify all bonuses stack correctly

**Expected Tick Data:**
- Equipment bonuses are the sum of all equipped items
- Each slot contributes independently
- Bonuses apply immediately on equip (same tick)
- Negative bonuses reduce effectiveness (e.g., -30 magic makes spells splash more)

**Verification:**
- Total attack bonus = sum of all equipped items' attack bonuses
- Total strength = sum of strength bonuses
- Total defence = sum of defence bonuses per style

**ScapeAPI Equivalent:**
```
equipment
# Shows all equipped items and total bonuses
# Slash attack: +45, Melee strength: +44
# Defence bonuses from platebody
```

---

### TEST-1602: Level Requirement Enforcement
**Category:** Requirements
**ScapeAPI Command:** `equip`
**Location:** Any area
**Requirements:** Item above your level (e.g., rune scimitar needs 40 Attack)

**Steps:**
1. With 39 Attack, attempt to equip rune scimitar (requires 40)
2. Record error message
3. Level to 40 Attack
4. Successfully equip

**Expected Tick Data:**
- Cannot equip: "You need an Attack level of 40 to equip this item"
- Item stays in inventory
- No stat changes occur
- At required level: equip succeeds normally

**Verification:**
- Level requirement is strict (cannot bypass)
- Boosted levels DO count for equipping in OSRS
- Message specifies the required level and skill

**ScapeAPI Equivalent:**
```
equip rune scimitar
# Error: "You need an Attack level of 40"
# At level 40: equip succeeds
equipment
```

---

### TEST-1603: Two-Handed Weapon Slot Behavior
**Category:** Slot Mechanics
**ScapeAPI Command:** `equip`
**Location:** Any area
**Requirements:** Two-handed weapon (godsword), shield

**Steps:**
1. Equip a shield
2. Equip a two-handed weapon
3. Verify shield is moved to inventory
4. Try with full inventory

**Expected Tick Data:**
- Two-handed weapon occupies weapon AND shield slots
- Existing shield moves to inventory on equip
- If inventory full: "You don't have enough free inventory space"
- Cannot equip 2h weapon + shield simultaneously

**Verification:**
- Shield auto-unequipped when equipping 2h
- Need 1 free inventory slot for the displaced shield
- Both slots occupied by the 2h weapon

**ScapeAPI Equivalent:**
```
equip dragon defender
equip armadyl godsword
equipment
# Weapon: armadyl godsword
# Shield: empty
inventory
# Dragon defender in inventory
```

---

### TEST-1604: Barrows Set Effect
**Category:** Set Bonuses
**ScapeAPI Command:** `equipment`
**Location:** In combat
**Requirements:** Full Dharok's set (helm, platebody, platelegs, greataxe)

**Steps:**
1. Equip full Dharok's set
2. Lower HP to 1
3. Attack a target and record max hit
4. Compare with max hit at full HP

**Expected Tick Data:**
- Dharok's set effect: damage scales with missing HP
- Formula: max_hit * (1 + (max_HP - current_HP) / 100 * max_HP / 100)
- At 1 HP with 99 max HP: massive damage multiplier
- All 4 pieces required for the set effect
- Removing any piece disables the effect

**Verification:**
- Max hit at 1 HP is significantly higher than at full HP
- Set effect only active with ALL 4 pieces
- Damage multiplier matches the formula

**ScapeAPI Equivalent:**
```
equip dharoks helm
equip dharoks platebody
equip dharoks platelegs
equip dharoks greataxe
maxhit
# At low HP: much higher max hit
```

---

### TEST-1605: Prayer Bonus Effect on Drain Rate
**Category:** Prayer Bonus
**ScapeAPI Command:** `equipment`, `pray`
**Location:** In combat with prayer active
**Requirements:** Equipment with prayer bonus

**Steps:**
1. Activate a prayer with no prayer bonus equipment, record drain rate
2. Equip items with prayer bonus (e.g., monk robes +6 each = +12 total)
3. Record new drain rate
4. Compare

**Expected Tick Data:**
- Prayer drain formula: base_drain / (1 + prayer_bonus / 30)
- At +0 bonus: full drain rate
- At +30 bonus: drain rate halved
- At +60 bonus: drain rate at 1/3
- Higher prayer bonus = prayers last longer

**Verification:**
- Drain rate reduction matches formula
- Each point of prayer bonus contributes equally
- Effect is smooth (not tiered)

**ScapeAPI Equivalent:**
```
equip monk robes
equipment
# Prayer bonus: +12
pray protect from melee
# Drain rate should be lower than without prayer bonus
```

---

### TEST-1606: Weapon Speed by Type
**Category:** Weapon Properties
**ScapeAPI Command:** `combat`
**Location:** Any combat area
**Requirements:** Various weapon types

**Steps:**
1. Equip dagger (speed 4), attack and verify
2. Equip scimitar (speed 4), attack and verify
3. Equip longsword (speed 5), attack and verify
4. Equip 2h sword (speed 7), attack and verify
5. Equip whip (speed 4), attack and verify

**Expected Tick Data:**
- Dagger: 4 ticks, Scimitar: 4 ticks
- Longsword: 5 ticks, Battleaxe: 6 ticks
- 2h sword: 7 ticks, Warhammer: 6 ticks
- Whip: 4 ticks, Rapier: 4 ticks
- Staff: 4 ticks (melee), 5 ticks (spell casting)

**Verification:**
- Each weapon type has a fixed attack speed
- Speed is consistent regardless of target
- Rapid style (ranged) reduces speed by 1

**ScapeAPI Equivalent:**
```
equip rune dagger
combat
# Attack speed: 4 ticks
equip rune 2h sword
combat
# Attack speed: 7 ticks
```

---

### TEST-1607: Equipment Weight Effect
**Category:** Weight
**ScapeAPI Command:** `equipment`
**Location:** Any area
**Requirements:** Heavy and light equipment

**Steps:**
1. Equip rune platebody (22 kg) and record total weight
2. Switch to graceful top (-5 kg) and record total weight
3. Calculate weight difference

**Expected Tick Data:**
- Rune platebody: 22 kg
- Rune platelegs: 9.5 kg
- Graceful top: -5 kg
- Graceful full set: -23 kg total
- Weight affects run energy drain rate

**Verification:**
- Equipment weight contributes to total character weight
- Negative weight items reduce total weight
- Weight is sum of inventory + equipment weights

**ScapeAPI Equivalent:**
```
equip rune platebody
# Weight increases by 22 kg
equip graceful top
# Weight decreases by 5 kg
```

---

### TEST-1608: Degradable Equipment (Barrows)
**Category:** Degradation
**ScapeAPI Command:** `equipment`
**Location:** In combat
**Requirements:** Barrows equipment (any piece)

**Steps:**
1. Equip Barrows equipment (e.g., Guthan's warspear)
2. Attack targets for extended period
3. Check degradation status
4. Continue until fully degraded

**Expected Tick Data:**
- Barrows items degrade over 15 hours of combat (~90,000 ticks)
- Degradation stages: 100, 75, 50, 25, 0
- At 0: item becomes broken (Barrows item 0), must be repaired
- Broken items provide no bonuses
- Repair cost depends on Smithing level and repair location

**Verification:**
- Degradation occurs during combat only (not idle)
- Stages change at 25% intervals
- Broken items must be repaired before use

**ScapeAPI Equivalent:**
```
equip guthan's warspear
# Use in combat
# Degrades over time
# At 0: becomes broken, must repair
```

---

### TEST-1609: Ava's Device Ammo Recovery
**Category:** Equipment Effects
**ScapeAPI Command:** `equipment`
**Location:** Ranged combat
**Requirements:** Ava's accumulator or assembler

**Steps:**
1. Equip Ava's accumulator
2. Fire 100 arrows
3. Count arrows remaining vs arrows fired

**Expected Tick Data:**
- Ava's accumulator: 72% recovery, 8% lost, 20% ground
- Ava's assembler: 80% recovery, 20% lost, 0% ground
- Recovered arrows go back to ammo slot
- Works with arrows, bolts, darts, knives, javelins
- Does not work with certain ammo types

**Verification:**
- Recovery rate matches expected percentage (within statistical margin)
- Approximately 72-80% of ammo saved over 100+ attacks

**ScapeAPI Equivalent:**
```
equip ava's assembler
inventory
# 100 arrows
# Fire 100 arrows
inventory
# ~80 arrows remaining (80% recovery)
```

---

### TEST-1610: Ring of Wealth Effect
**Category:** Equipment Effects
**ScapeAPI Command:** `equipment`
**Location:** PvM combat
**Requirements:** Ring of wealth (imbued for wilderness)

**Steps:**
1. Kill 500 monsters without ring of wealth
2. Kill 500 monsters with ring of wealth
3. Compare rare drop table hits

**Expected Tick Data:**
- Ring of wealth: removes empty slots from the rare drop table
- Does NOT increase drop rates of unique items
- Increases chance of getting something from the rare drop table (vs nothing)
- Imbued version: increases clue scroll drop rate in wilderness

**Verification:**
- More rare drop table hits with ring equipped
- Does not affect unique item drop rates
- Effect is passive while worn

**ScapeAPI Equivalent:**
```
equip ring of wealth
attack monster
# Improved rare drop table odds
```

---

### TEST-1611: Amulet of Glory Gem Finding
**Category:** Equipment Effects
**ScapeAPI Command:** `mine`
**Location:** Any mining area
**Requirements:** Charged amulet of glory

**Steps:**
1. Mine 500 rocks without glory, count gems found
2. Mine 500 rocks with glory, count gems found
3. Compare rates

**Expected Tick Data:**
- Without glory: 1/256 chance of gem per mining action
- With glory: 1/86 chance of gem per mining action
- Approximately 3x more gems with glory
- Glory must be equipped (not just in inventory)

**Verification:**
- Gem rate approximately 1/86 with glory (within statistical margin)
- Approximately 3x improvement over no glory

**ScapeAPI Equivalent:**
```
equip amulet of glory
mine
# ~1/86 chance of gem per mining action
```

---

### TEST-1612: Quest-Locked Equipment
**Category:** Requirements
**ScapeAPI Command:** `equip`
**Location:** Any area
**Requirements:** Quest-locked item (e.g., dragon scimitar requires Monkey Madness)

**Steps:**
1. Without Monkey Madness complete, try to equip dragon scimitar
2. Record error message
3. Complete Monkey Madness
4. Equip successfully

**Expected Tick Data:**
- "You need to complete [Quest Name] to equip this"
- Quest requirement checked on equip attempt
- Both skill and quest requirements must be met
- Some items have multiple requirements (quest + skill)

**Verification:**
- Quest lock prevents equipping
- Correct error message displayed
- Successfully equips after quest completion

**ScapeAPI Equivalent:**
```
equip dragon scimitar
# Error: "You need to complete Monkey Madness"
# After quest: equips successfully
```

# Combat Ranged Tests

## Overview
Ranged combat uses the Ranged skill for both accuracy and damage. Attacks consume ammunition (arrows, bolts, darts, knives) and have a projectile travel time based on distance. This file tests ranged mechanics including ammo consumption, attack distance, projectile delay, and bolt/arrow-specific effects.

## Prerequisites
- 70+ Ranged recommended
- Multiple ranged weapons: shortbow, crossbow, blowpipe, knives
- Various ammunition: arrows, bolts, darts
- Ava's accumulator/assembler for ammo recovery tests
- Ranged potions

---

## Tests

### TEST-0401: Shortbow Attack Speed
**Category:** Weapon Speed
**ScapeAPI Command:** `attack` with shortbow
**Location:** Lumbridge cows
**Requirements:** Maple shortbow, mithril arrows

**Steps:**
1. Equip maple shortbow and mithril arrows
2. Set style to Accurate
3. Attack a cow from 5 tiles away
4. Record tick interval between attacks

**Expected Tick Data:**
- Shortbow attack speed: 4 ticks (2.4 seconds)
- On Rapid style: 3 ticks (1.8 seconds)
- Arrow projectile animation flies from player to target
- Projectile travel adds 1 tick for every ~3 tiles of distance (visual only)
- Damage applies on the hitsplat tick, not the projectile launch tick

**Verification:**
- 4 ticks on accurate, 3 ticks on rapid
- Arrow consumed on the attack tick
- Damage calculates on attack tick, displays after projectile arrives

**ScapeAPI Equivalent:**
```
equip maple shortbow
equip mithril arrow
style accurate
attack cow
combat
# Verify attack speed is 4 ticks
```

---

### TEST-0402: Crossbow Attack Speed
**Category:** Weapon Speed
**ScapeAPI Command:** `attack` with crossbow
**Location:** Lumbridge cows
**Requirements:** Rune crossbow, broad bolts

**Steps:**
1. Equip rune crossbow and broad bolts
2. Set style to Accurate
3. Attack a cow
4. Record tick interval between attacks

**Expected Tick Data:**
- Crossbow attack speed: 6 ticks (3.6 seconds) on accurate
- 5 ticks on rapid
- Bolt consumed on the attack tick
- Higher max hit than shortbow per hit, but slower

**Verification:**
- 6 ticks accurate, 5 ticks rapid
- One bolt consumed per attack
- Max hit is higher than shortbow

**ScapeAPI Equivalent:**
```
equip rune crossbow
equip broad bolts
style accurate
attack cow
combat
# Verify attack speed is 6 ticks
```

---

### TEST-0403: Thrown Weapon Speed (Darts/Knives)
**Category:** Weapon Speed
**ScapeAPI Command:** `attack` with darts
**Location:** Lumbridge cows
**Requirements:** Rune darts or rune knives

**Steps:**
1. Equip rune darts (they go in weapon slot)
2. Set style to Rapid
3. Attack a cow
4. Record tick interval

**Expected Tick Data:**
- Darts attack speed on rapid: 2 ticks (1.2 seconds) -- fastest in the game
- Darts on accurate: 3 ticks
- One dart consumed per attack
- Low max hit per dart but very fast

**Verification:**
- 2 ticks on rapid (fastest ranged weapon)
- Each attack consumes exactly one dart from the stack
- Stack decreases by 1 per attack tick

**ScapeAPI Equivalent:**
```
equip rune dart
style rapid
attack cow
combat
# Verify attack speed is 2 ticks
```

---

### TEST-0404: Ammo Consumption and Recovery (Ava's Device)
**Category:** Ammunition
**ScapeAPI Command:** `inventory` (track ammo count)
**Location:** Any combat area
**Requirements:** Ava's accumulator/assembler equipped, 50+ arrows

**Steps:**
1. Count arrows in inventory (e.g., 50 mithril arrows)
2. Equip Ava's accumulator and a bow
3. Attack and kill 20 targets
4. Count remaining arrows

**Expected Tick Data:**
- Without Ava's: 1 arrow consumed per attack, some drop on ground
- With Ava's accumulator: 72% chance to recover, 8% chance lost, 20% chance drops on ground
- With Ava's assembler: 80% recovery, 20% chance lost, no ground drops
- Arrows recovered go directly back to ammo slot

**Verification:**
- Over 100 attacks, approximately 72-80% of ammo recovered
- Compare ammo consumed with and without Ava's device
- ScapeAPI-AI must implement ammo recovery rates

**ScapeAPI Equivalent:**
```
equip ava's accumulator
inventory
# Note arrow count
attack cow
# Kill 20 cows
inventory
# Compare arrow count
```

---

### TEST-0405: Ranged Attack Distance
**Category:** Range Mechanics
**ScapeAPI Command:** `attack` from various distances
**Location:** Open area with spread-out NPCs
**Requirements:** Any ranged weapon

**Steps:**
1. Equip a longbow (10-tile range)
2. Stand 10 tiles from a target and attack
3. Equip a shortbow (7-tile range)
4. Stand 8 tiles away and try to attack
5. Record whether attack initiates or player walks closer

**Expected Tick Data:**
- Longbow range: 10 tiles, attack initiates from 10 tiles
- Shortbow range: 7 tiles, from 8 tiles player walks 1 tile closer first
- If target is in range, attack fires immediately
- If out of range, player walks until in range, then attacks

**Verification:**
- Weapon range determines maximum attack distance
- Player automatically moves to close the gap if out of range
- No attack fires until player is within weapon range

**ScapeAPI Equivalent:**
```
equip maple longbow
attack cow
# Should attack from 10 tiles away
equip maple shortbow
attack cow
# May need to walk closer first
```

---

### TEST-0406: Ranged Rapid Style Speed Bonus
**Category:** Attack Styles
**ScapeAPI Command:** `style rapid`
**Location:** Any combat area
**Requirements:** Any ranged weapon

**Steps:**
1. Record attack speed on Accurate style
2. Switch to Rapid style
3. Record attack speed on Rapid
4. Compare

**Expected Tick Data:**
- Rapid style reduces attack speed by 1 tick
- Shortbow: Accurate 4 ticks -> Rapid 3 ticks
- Crossbow: Accurate 6 ticks -> Rapid 5 ticks
- Rapid adds +0 to effective ranged level (no accuracy bonus)

**Verification:**
- Exactly 1 tick faster on Rapid
- Rapid grants Ranged XP only (no Defence)
- Accurate grants Ranged XP with +3 effective ranged

**ScapeAPI Equivalent:**
```
style accurate
combat
# Note attack speed
style rapid
combat
# Attack speed should be 1 tick less
```

---

### TEST-0407: Ranged XP Distribution
**Category:** XP System
**ScapeAPI Command:** `skills`
**Location:** Any combat area
**Requirements:** Any ranged weapon

**Steps:**
1. Record current Ranged and Hitpoints XP
2. Set style to Accurate
3. Deal 100 total damage
4. Record new XP values
5. Set style to Longrange
6. Deal 100 total damage
7. Record new XP values

**Expected Tick Data:**
- Accurate: Ranged XP = damage * 4, Hitpoints XP = damage * 1.33
- Longrange: Ranged XP = damage * 2, Defence XP = damage * 2, Hitpoints XP = damage * 1.33
- Rapid: Ranged XP = damage * 4, Hitpoints XP = damage * 1.33

**Verification:**
- Longrange splits XP between Ranged and Defence
- Accurate and Rapid give full Ranged XP
- Total combat XP per damage is always 4x

**ScapeAPI Equivalent:**
```
style accurate
skills
attack cow
# Deal 100 damage total
skills
# Ranged XP should increase by 400
# Hitpoints XP should increase by 133
```

---

### TEST-0408: Ranged Max Hit Calculation
**Category:** Damage Formula
**ScapeAPI Command:** `maxhit`
**Location:** Any area
**Requirements:** Known ranged level and equipment

**Steps:**
1. Record ranged level (e.g., 75)
2. Record equipment ranged strength bonus
3. Set style to accurate (+3 effective ranged)
4. Calculate: effective ranged = (75) * 1.0 + 3 + 8 = 86
5. Max hit = floor(0.5 + 86 * (ranged_str + 64) / 640)
6. Attack 200+ times, record highest damage

**Expected Tick Data:**
- Max damage observed should match calculated max hit
- No damage exceeds calculated max hit
- Damage distribution is uniform 0 to max hit

**Verification:**
- Formula produces correct max hit
- Observed max matches calculated

**ScapeAPI Equivalent:**
```
maxhit
# Compare with manual calculation
```

---

### TEST-0409: Bolt Special Effects (Ruby Bolts)
**Category:** Bolt Effects
**ScapeAPI Command:** `attack` with ruby bolts (e)
**Location:** Any monster with high HP
**Requirements:** Rune crossbow, ruby bolts (e), 63+ Ranged

**Steps:**
1. Equip rune crossbow and ruby bolts (e)
2. Attack a high-HP target (e.g., a boss or strong monster)
3. Watch for red bolt special effect (Blood Forfeit)
4. Record the special proc damage and HP cost

**Expected Tick Data:**
- Ruby bolt proc chance: 6% (11% with Kandarin hard diary)
- On proc: deals 20% of target's current HP as bonus damage
- Player loses 10% of their own current HP
- Special graphic effect (red bolt graphic)
- Proc damage is capped at 100 in PvM

**Verification:**
- Proc rate approximately 6% over many attacks
- Proc damage = 20% of target's current HP (capped at 100)
- Player HP decreases by 10% on proc

**ScapeAPI Equivalent:**
```
equip ruby bolts (e)
attack boss
hp
# Watch for bolt proc, check HP decrease
```

---

### TEST-0410: Chinchompa AoE Damage
**Category:** AoE Mechanics
**ScapeAPI Command:** `attack` with chinchompa
**Location:** Multi-combat area with stacked monsters (Monkey Madness 2 tunnels)
**Requirements:** Red or black chinchompas, 45+ Ranged

**Steps:**
1. Equip red chinchompas
2. Stand near a cluster of 5+ monsters in multi-combat
3. Attack one monster in the cluster
4. Record damage to all monsters in the AoE

**Expected Tick Data:**
- Chinchompa hits all targets in a 3x3 area centered on the primary target
- Each target takes an independent accuracy and damage roll
- Primary target uses normal accuracy
- Secondary targets use the same accuracy roll
- One chinchompa consumed per attack regardless of targets hit

**Verification:**
- Multiple hitsplats appear on multiple monsters on the same tick
- Each target takes independent damage (0 to max hit each)
- One chinchompa consumed per throw

**ScapeAPI Equivalent:**
```
equip red chinchompa
attack monkey
# Multiple monsters should take damage
```

---

### TEST-0411: Longrange Style Distance Bonus
**Category:** Attack Styles
**ScapeAPI Command:** `style longrange`
**Location:** Open area with monsters
**Requirements:** Any ranged weapon

**Steps:**
1. Note weapon range on Accurate (e.g., shortbow = 7)
2. Switch to Longrange style
3. Attempt to attack from 9 tiles away
4. Record whether attack initiates without walking

**Expected Tick Data:**
- Longrange adds +2 to weapon attack range
- Shortbow: 7 -> 9 tiles
- Crossbow: 7 -> 9 tiles
- Attack initiates from farther away on Longrange
- Longrange also grants Defence XP

**Verification:**
- Attack range increases by exactly 2 tiles
- Player can attack from farther without moving
- Defence XP is granted alongside Ranged XP

**ScapeAPI Equivalent:**
```
style longrange
attack cow
# Should be able to attack from +2 tiles farther
```

---

### TEST-0412: Ranged Through Obstacles (Safespot)
**Category:** Line of Sight
**ScapeAPI Command:** `attack` from behind obstacle
**Location:** Moss giants behind Varrock sewer rocks
**Requirements:** Any ranged weapon, access to Varrock sewer

**Steps:**
1. Position behind a rock/obstacle that a melee NPC cannot path around
2. Attack the NPC with ranged
3. Observe NPC behavior (stuck behind obstacle)
4. Record all damage dealt without taking damage

**Expected Tick Data:**
- Ranged attacks connect over the obstacle
- NPC attempts to melee but cannot reach player
- NPC takes damage each tick at weapon speed
- Player takes zero damage (safespotted)
- NPC does not de-aggro while being attacked

**Verification:**
- Ranged attacks work over obstacles if line of sight exists
- NPC pathfinding cannot solve the obstacle
- Safe spotting is a valid mechanic

**ScapeAPI Equivalent:**
```
# Position behind obstacle
attack moss giant
# Should be able to attack without taking damage
```

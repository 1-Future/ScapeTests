# Monster Tests

## Overview
Monsters are attackable NPCs with combat stats, drop tables, respawn timers, and various types/immunities. This file tests monster combat behavior, aggression mechanics, drop tables, respawn timing, and type-specific interactions like Slayer requirements.

## Prerequisites
- Various combat levels and gear
- Slayer helm for on-task bonuses
- Access to monsters across multiple areas
- Ring of wealth for drop table testing

---

## Tests

### TEST-2101: Monster Combat Level Calculation
**Category:** Stats
**ScapeAPI Command:** `attack`
**Location:** Any monster
**Requirements:** None

**Steps:**
1. Check a cow's combat level (2) and verify against stats
2. Check a guard's combat level (21) and verify
3. Check a moss giant's combat level (42) and verify

**Expected Tick Data:**
- NPC combat level formula differs from player formula
- Based on: max of (attack, strength, magic, ranged) + defence + hitpoints
- Exact formula: varies but approximates offensive + defensive stats
- Combat level is displayed on right-click

**Verification:**
- Displayed combat level matches stats
- ScapeAPI-AI monster combat levels must match

**ScapeAPI Equivalent:**
```
nearby
# Shows monster combat levels
# Cow: level 2, Guard: level 21
```

---

### TEST-2102: Monster Respawn Timer
**Category:** Respawning
**ScapeAPI Command:** `nearby`
**Location:** Lumbridge cows, Varrock guards
**Requirements:** Ability to kill the monster

**Steps:**
1. Kill a cow, record death tick
2. Wait and record respawn tick
3. Kill a guard, record death and respawn ticks
4. Compare respawn timers

**Expected Tick Data:**
- Cow respawn: ~25 ticks (15 seconds)
- Guard respawn: ~25 ticks (15 seconds)
- Boss monsters: 60-600+ ticks
- Respawn at original spawn tile
- Respawn with full HP and stats

**Verification:**
- Respawn timers are consistent per monster type
- Respawn at spawn point (not death tile)

**ScapeAPI Equivalent:**
```
attack cow
# Kill cow
# Wait respawn timer
nearby
# Cow back at spawn point
```

---

### TEST-2103: Drop Table Roll (Common Drops)
**Category:** Drops
**ScapeAPI Command:** `attack` (kill and loot)
**Location:** Hill giants (Edgeville dungeon)
**Requirements:** Combat gear

**Steps:**
1. Kill 100 hill giants
2. Record every drop
3. Calculate drop rates for common items
4. Compare with known drop table

**Expected Tick Data:**
- Hill giant drops: big bones (100%), limpwurt root, coins, herbs, etc.
- 100% drops always appear (bones, ashes)
- Common drops: ~1/16 to 1/32 chance
- Uncommon drops: ~1/64 to 1/128
- Loot appears on death tile on the death tick

**Verification:**
- 100% drops always present
- Common drop rates within expected ranges
- Loot spawns on the correct tile

**ScapeAPI Equivalent:**
```
attack hill giant
# Kill and check loot
pickup big bones
inventory
# Big bones always drop
```

---

### TEST-2104: Rare Drop Table
**Category:** Drops
**ScapeAPI Command:** `attack`
**Location:** Any monster with rare drop table access
**Requirements:** Ring of wealth (optional)

**Steps:**
1. Kill 1000+ monsters that access the rare drop table
2. Record rare drop table hits (half shield, dragon spear, etc.)
3. Compare with and without ring of wealth

**Expected Tick Data:**
- Rare drop table: shared loot pool accessed by many monsters
- Items: shield left half, dragon spear, rune spear, dragonstone
- Ring of wealth removes empty slots from the table
- Without RoW: can roll "nothing" on rare table
- With RoW: always get an item when rare table is hit

**Verification:**
- Rare table hit rate matches monster-specific rate
- RoW improves rare table rewards (removes nothing rolls)
- Specific item rates within the rare table match

**ScapeAPI Equivalent:**
```
equip ring of wealth
attack monster
# Kill 1000+ monsters
# Track rare drop table hits
```

---

### TEST-2105: Monster Aggression (Level-Based)
**Category:** Aggression
**ScapeAPI Command:** `nearby`
**Location:** Stronghold of Security
**Requirements:** Various combat levels

**Steps:**
1. At low combat level, enter area with aggressive monsters
2. Record which monsters attack
3. Level up combat and return
4. Record which monsters no longer aggro

**Expected Tick Data:**
- Aggro rule: monsters aggro if player_combat <= monster_combat * 2
- A level 5 monster aggros players level 10 or below
- Player level 11+: level 5 monster is no longer aggressive
- Aggro check happens per tick when player is in range
- Tolerance timer: ~15 minutes then aggro stops

**Verification:**
- Aggro threshold matches formula: player_level <= NPC_level * 2
- Above threshold: monster ignores player
- Tolerance timer still applies to level-appropriate monsters

**ScapeAPI Equivalent:**
```
nearby
# At combat level 10: level 5 monsters attack
# At combat level 11: level 5 monsters ignore you
```

---

### TEST-2106: Slayer Monster Requirements
**Category:** Slayer
**ScapeAPI Command:** `attack`
**Location:** Slayer dungeon (Nieve's cave)
**Requirements:** Various Slayer levels

**Steps:**
1. Try to attack an Aberrant Spectre without nose peg (13 Slayer)
2. Record failure message
3. Equip nose peg and try again
4. Try to attack a Kraken without 87 Slayer

**Expected Tick Data:**
- Some monsters require a Slayer level to damage
- Without requirement: "You need a Slayer level of X to attack this"
- Some need special equipment (nose peg, mirror shield, etc.)
- Without special equipment: you take damage or can't fight
- XP only granted if you have the Slayer level

**Verification:**
- Slayer level requirement strictly enforced
- Equipment requirements enforced (specific to monster type)
- Cannot deal damage without meeting requirements

**ScapeAPI Equivalent:**
```
attack aberrant spectre
# Error: "You need a Slayer level of 60"
# Or: you need a nose peg equipped
```

---

### TEST-2107: Monster Max Hit Verification
**Category:** Combat Stats
**ScapeAPI Command:** `hp` (track damage taken)
**Location:** Known monster (e.g., Hill Giant max hit 6)
**Requirements:** Sufficient HP

**Steps:**
1. Let a hill giant attack you 200+ times without protection prayer
2. Record highest damage received
3. Verify against known max hit (6)

**Expected Tick Data:**
- Hill giant max hit: 6
- Damage distribution: 0-6 per hit (uniform with misses)
- No damage should exceed 6
- Miss (0 blue hitsplat) also possible

**Verification:**
- No damage exceeds known max hit
- Distribution is approximately uniform 0 to max hit
- ScapeAPI-AI monster max hits must match

**ScapeAPI Equivalent:**
```
# Let hill giant attack
# Max damage should not exceed 6
hp
```

---

### TEST-2108: Monster Types and Weakness Bonuses
**Category:** Types
**ScapeAPI Command:** `attack`
**Location:** Vampyre area (Morytania), dragon area
**Requirements:** Specific weapons (wolfbane, dragonfire shield)

**Steps:**
1. Attack a vampyre without a special weapon (blisterwood, etc.)
2. Observe damage is 0 or very reduced
3. Equip proper weapon and attack again
4. Record full damage

**Expected Tick Data:**
- Vampyres: immune to most weapons, require silver/blisterwood
- Dragons: breathe dragonfire (reduced by anti-dragon shield)
- Undead: weak to Salve amulet (+20% damage)
- Demons: weak to Arclight (+70% accuracy and damage)

**Verification:**
- Type-specific immunities prevent damage
- Correct weapons bypass immunities
- Bonus damage from type-specific gear matches expected multipliers

**ScapeAPI Equivalent:**
```
equip arclight
attack demon
# 70% bonus accuracy and damage
```

---

### TEST-2109: Monster Defense Bonuses by Style
**Category:** Defence
**ScapeAPI Command:** `attack`
**Location:** Steel dragon (high melee def, low magic def)
**Requirements:** Melee and magic gear

**Steps:**
1. Attack a steel dragon with melee, record hit rate over 100 attacks
2. Attack with magic, record hit rate over 100 attacks
3. Compare

**Expected Tick Data:**
- Steel dragon: very high melee/ranged defence, lower magic defence
- Melee hit rate: very low (lots of splashes)
- Magic hit rate: much higher
- This demonstrates why certain monsters have "best" attack styles

**Verification:**
- Hit rate matches accuracy formula using monster's specific defence bonuses
- Magic works better against high-armored targets
- Attack style matters for efficiency

**ScapeAPI Equivalent:**
```
style melee
attack steel dragon
# Low hit rate
style magic
attack steel dragon
# Higher hit rate
```

---

### TEST-2110: Multi-Combat vs Single-Combat Areas
**Category:** Area Rules
**ScapeAPI Command:** `attack`
**Location:** Single-combat (most areas) vs multi-combat (God Wars Dungeon)
**Requirements:** Combat gear

**Steps:**
1. In single combat: attack a monster, have another monster try to attack you
2. Observe only one attacker at a time
3. In multi-combat: have multiple monsters attacking simultaneously

**Expected Tick Data:**
- Single combat: only 1 attacker and 1 target at a time
- PJ timer: must wait after combat ends before re-engaging with different target
- Multi-combat: unlimited attackers/targets
- Indicated by crossed swords icon (multi) or single sword (single)

**Verification:**
- Single combat enforced (only 1v1)
- Multi-combat allows piling
- Area designation correct

**ScapeAPI Equivalent:**
```
attack monster
# In single combat: other monsters can't attack you
# In multi-combat: multiple monsters can attack
```

---

### TEST-2111: Loot Pile Stacking
**Category:** Drops
**ScapeAPI Command:** `pickup`
**Location:** Any area with killed monsters
**Requirements:** Kills multiple monsters on same tile

**Steps:**
1. Kill two monsters on the same tile
2. Record all loot visible on that tile
3. Pick up items

**Expected Tick Data:**
- Multiple drops can stack on the same tile
- Most recent drops appear on top
- Items from different kills are all visible
- Items sorted by value (highest on top)
- Player-specific visibility rules apply

**Verification:**
- All drops visible on the same tile
- Can pick up individual items from the pile
- Visibility follows standard drop rules

**ScapeAPI Equivalent:**
```
attack monster
attack monster
# Both killed on same tile
pickup
# All loot from both kills available
```

---

### TEST-2112: Pet Drop Mechanic
**Category:** Pet Drops
**ScapeAPI Command:** `attack`
**Location:** Any boss with pet drop
**Requirements:** High combat stats, boss access

**Steps:**
1. Kill a boss repeatedly (e.g., Vorkath: 1/3000 pet chance)
2. Record kill count
3. Eventually receive pet (very rare)

**Expected Tick Data:**
- Pet rolls happen on boss kill
- Rate: varies by boss (typically 1/3000 to 1/5000)
- Pet follows the player after obtaining
- "You have a funny feeling like you're being followed"
- Pet can be insured at Probita

**Verification:**
- Pet roll is independent per kill
- Drop rate matches known rate (statistical verification)
- Pet follows player on receive

**ScapeAPI Equivalent:**
```
attack boss
kc
# Kill count tracked
# Pet roll: 1/3000 per kill
```

---

### TEST-2113: Monster Attack Styles
**Category:** Combat
**ScapeAPI Command:** `pray`
**Location:** Various monsters
**Requirements:** Protection prayers

**Steps:**
1. Fight a monster that uses melee only (cow)
2. Protect from Melee: takes 0 damage
3. Fight a monster that uses magic (fire giant)
4. Protect from Magic: takes 0 damage

**Expected Tick Data:**
- Each monster uses specific attack styles (melee, ranged, magic, or mixed)
- Protection prayer for the correct style blocks 100% in PvM
- Some monsters switch styles (must prayer switch)
- Boss monsters often use all three styles

**Verification:**
- Correct protection prayer blocks damage completely
- Wrong prayer provides no protection
- Multi-style monsters require prayer switching

**ScapeAPI Equivalent:**
```
pray protect from melee
attack cow
hp
# No damage taken (correct prayer)
```

---

### TEST-2114: Safe Spot Behavior
**Category:** AI Pathing
**ScapeAPI Command:** `attack`
**Location:** Moss giants behind obstacles
**Requirements:** Ranged/magic weapon

**Steps:**
1. Position behind an obstacle that blocks NPC pathing
2. Attack NPC with ranged/magic
3. Observe NPC stuck trying to path to you

**Expected Tick Data:**
- NPC tries to pathfind to player
- If no valid path: NPC walks back and forth or stands still
- NPC remains attackable while stuck
- Player takes no damage (safe spot)
- NPC does not de-aggro while being attacked

**Verification:**
- NPC pathfinding cannot solve the obstacle
- NPC remains in combat (does not reset)
- Safe spotting is a valid mechanic

**ScapeAPI Equivalent:**
```
# Position behind obstacle
attack monster
# Monster cannot reach you
# You deal damage, take none
```

---

### TEST-2115: Cannon Placement and Firing
**Category:** Equipment
**ScapeAPI Command:** N/A
**Location:** Multi-combat area
**Requirements:** Dwarf multicannon, cannonballs, Dwarf Cannon quest

**Steps:**
1. Set up dwarf multicannon
2. Load with cannonballs
3. Record firing speed and damage

**Expected Tick Data:**
- Cannon fires every 1 tick, rotating 45 degrees each tick
- Full rotation: 8 ticks
- Cannon has its own accuracy roll (based on player's ranged stats)
- Max hit: up to 30 (player ranged level dependent)
- Uses 1 cannonball per shot
- Can hit multiple targets per rotation

**Verification:**
- 1 shot per tick, full rotation in 8 ticks
- Accuracy and damage based on player ranged stats
- Cannonball consumption per shot

**ScapeAPI Equivalent:**
```
# Set up cannon
# Fires every tick
# Uses player ranged stats for accuracy
```

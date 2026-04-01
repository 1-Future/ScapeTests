# Combat Formula Tests

## Overview
OSRS combat uses specific mathematical formulas to determine accuracy and damage. This file provides rigorous tests of the accuracy roll system, max hit calculations, effective level formulas, and interaction between all combat modifiers. These tests produce the exact numbers ScapeAPI-AI must replicate.

## Prerequisites
- Multiple accounts or stat levels to test various configurations
- DPS calculator for cross-referencing
- Monsters with KNOWN stats (from wiki data mining)
- Full sets of equipment with known bonuses

---

## Tests

### TEST-0801: Effective Attack Level Calculation
**Category:** Formula Verification
**ScapeAPI Command:** `combat`
**Location:** Any area
**Requirements:** Known attack level, potions, prayer

**Steps:**
1. Base attack level: 75
2. No potion, no prayer, accurate style
3. Calculate: (75 + 0) * 1.0 = 75, floor = 75, +3 (accurate) +8 = 86
4. Drink super attack: boost = floor(75 * 0.15) + 5 = 16, boosted to 91
5. Calculate: (91 + 0) * 1.0 = 91, floor = 91, +3 +8 = 102
6. Add Piety (20% attack): (91) * 1.20 = 109.2, floor = 109, +3 +8 = 120
7. Verify each calculation step

**Expected Tick Data:**
- Step order matters: potion first, then prayer multiplier, then floor, then style bonus, then base offset, then void multiplier
- Each step produces a specific integer result
- The final effective level feeds into the attack roll

**Verification:**
- No potion, no prayer, accurate: 86
- Super attack, no prayer, accurate: 102
- Super attack, Piety, accurate: 120
- ScapeAPI-AI must calculate each step in this exact order

**ScapeAPI Equivalent:**
```
skills
# Base attack 75
drink super attack
pray piety
style accurate
combat
# Effective attack should be 120
```

---

### TEST-0802: Effective Strength Level Calculation
**Category:** Formula Verification
**ScapeAPI Command:** `maxhit`
**Location:** Any area
**Requirements:** Known strength level, potions, prayer

**Steps:**
1. Base strength: 80
2. No potion, no prayer, aggressive style
3. Calculate: (80) * 1.0 = 80, floor = 80, +3 (aggressive) +8 = 91
4. Super strength: boost = floor(80 * 0.15) + 5 = 17, boosted to 97
5. Calculate: (97) * 1.0 = 97, floor = 97, +3 +8 = 108
6. Piety (23% strength): (97) * 1.23 = 119.31, floor = 119, +3 +8 = 130

**Expected Tick Data:**
- Same step order as attack: potion, prayer, floor, style, offset, void
- Higher effective strength = higher max hit

**Verification:**
- No potion, no prayer, aggressive: 91
- Super strength, no prayer, aggressive: 108
- Super strength, Piety, aggressive: 130

**ScapeAPI Equivalent:**
```
skills
# Base strength 80
drink super strength
pray piety
style aggressive
maxhit
# Max hit should use effective strength 130
```

---

### TEST-0803: Max Hit Formula (Full Calculation)
**Category:** Formula Verification
**ScapeAPI Command:** `maxhit`
**Location:** Any area
**Requirements:** Rune scimitar (str bonus 44), 80 strength, aggressive style

**Steps:**
1. Effective strength: 91 (from TEST-0802 without potions)
2. Equipment strength bonus: 44 (rune scimitar only, no other str gear)
3. Max hit = floor(0.5 + effective_str * (equip_str + 64) / 640)
4. Max hit = floor(0.5 + 91 * (44 + 64) / 640)
5. Max hit = floor(0.5 + 91 * 108 / 640)
6. Max hit = floor(0.5 + 15.35625)
7. Max hit = floor(15.85625) = 15
8. Attack 200+ times and verify max damage is 15

**Expected Tick Data:**
- Max observed damage: 15
- No hit exceeds 15
- Damage distribution: approximately uniform 0-15

**Verification:**
- Calculated max hit = 15
- Add strength gear (berserker ring +4, amulet of fury +8): recalculate
- New equip str = 44 + 4 + 8 = 56
- New max hit = floor(0.5 + 91 * 120 / 640) = floor(0.5 + 17.0625) = 17

**ScapeAPI Equivalent:**
```
equip rune scimitar
maxhit
# Should output 15 (with 80 str, aggressive, no other gear)
equip berserker ring
equip amulet of fury
maxhit
# Should output 17
```

---

### TEST-0804: Attack Roll Calculation
**Category:** Formula Verification
**ScapeAPI Command:** `combat`
**Location:** Any area
**Requirements:** Known attack level and equipment bonus

**Steps:**
1. Effective attack level: 86 (75 attack, accurate, no potion/prayer)
2. Equipment stab bonus: +67 (rune scimitar slash bonus)
3. Attack roll = effective_attack * (equipment_bonus + 64)
4. Attack roll = 86 * (67 + 64) = 86 * 131 = 11,266

**Expected Tick Data:**
- Attack roll is a single integer value
- This value is compared against the target's defence roll
- Higher attack roll = higher hit chance

**Verification:**
- Calculate attack roll manually and verify ScapeAPI-AI uses the same formula
- Cross-reference with DPS calculators

**ScapeAPI Equivalent:**
```
combat
# Attack roll should be displayed or calculable
# Effective attack 86 * (slash bonus 67 + 64) = 11266
```

---

### TEST-0805: Defence Roll Calculation (Monster)
**Category:** Formula Verification
**ScapeAPI Command:** `attack` (target info)
**Location:** Guard (Varrock)
**Requirements:** None

**Steps:**
1. Look up Guard stats: Defence level 36, Defence bonuses (slash +25)
2. Calculate defence roll: (36 + 9) * (25 + 64) = 45 * 89 = 4,005
3. This is the defence roll for slash attacks against a Guard

**Expected Tick Data:**
- Monster defence roll: (defence_level + 9) * (defence_bonus + 64)
- The +9 accounts for the NPC's implicit style bonus and offset
- Players use a different formula: effective_defence * (defence_bonus + 64)

**Verification:**
- Defence roll = (36 + 9) * (25 + 64) = 4005 for guard slash defence
- ScapeAPI-AI monster defence must use NPC formula (not player formula)

**ScapeAPI Equivalent:**
```
attack guard
# Defence roll should be calculated as (def_level + 9) * (def_bonus + 64)
```

---

### TEST-0806: Hit Chance Formula Verification
**Category:** Formula Verification
**ScapeAPI Command:** `attack` (accuracy tracking)
**Location:** Varrock guards
**Requirements:** Known attack stats, rune scimitar

**Steps:**
1. Attack roll = 11,266 (from TEST-0804)
2. Defence roll = 4,005 (from TEST-0805)
3. Attack roll > Defence roll, so: hit_chance = 1 - (4005 + 2) / (2 * (11266 + 1))
4. hit_chance = 1 - 4007 / 22534 = 1 - 0.17783 = 0.82217
5. Approximately 82% hit rate
6. Attack guards 200+ times and record hit rate

**Expected Tick Data:**
- Over 200 attacks, approximately 164 hits and 36 misses (82/18 split)
- Statistical variance is expected (within +-5%)
- Hit rate when atk > def: 1 - (def_roll + 2) / (2 * (atk_roll + 1))
- Hit rate when atk <= def: atk_roll / (2 * (def_roll + 1))

**Verification:**
- Observed hit rate approximately 82% (within +-5% at 200 sample size)
- Both formula branches must be correct

**ScapeAPI Equivalent:**
```
attack guard
# Track hits/misses over 200 attacks
# Hit rate should be ~82%
```

---

### TEST-0807: Hit Chance When Defence Roll Exceeds Attack Roll
**Category:** Formula Verification
**ScapeAPI Command:** `attack`
**Location:** High defence monster (e.g., Dark beast)
**Requirements:** Low attack stats/gear

**Steps:**
1. Use a low-level weapon against a high-defence monster
2. Attack roll = 5,000 (example)
3. Defence roll = 12,000 (example)
4. Attack roll <= Defence roll: hit_chance = 5000 / (2 * 12001) = 5000 / 24002 = 0.2083
5. Approximately 21% hit rate
6. Attack 200+ times

**Expected Tick Data:**
- Mostly blue hitsplats (misses)
- Approximately 21% of attacks hit
- When hits land, damage is still 0 to max hit (uniform)

**Verification:**
- Both branches of the hit chance formula must be tested
- This tests the "attacker disadvantage" branch

**ScapeAPI Equivalent:**
```
# Use weak gear against strong monster
attack dark beast
# Hit rate should be approximately 21%
```

---

### TEST-0808: Void Knight Equipment Set Bonus
**Category:** Set Bonuses
**ScapeAPI Command:** `maxhit` with void
**Location:** Any area
**Requirements:** Full void melee (helm, top, bottom, gloves)

**Steps:**
1. Record max hit without void
2. Equip full void melee set
3. Record max hit with void
4. Calculate expected increase

**Expected Tick Data:**
- Void melee: +10% accuracy and +10% damage
- Effective level multiplied by 1.10 for both accuracy and damage
- Applied AFTER all other calculations (step 5 in effective level calc)
- All 4 pieces must be worn for the bonus

**Verification:**
- Max hit increases by approximately 10%
- Accuracy increases by 10%
- Removing any piece removes the entire bonus

**ScapeAPI Equivalent:**
```
equip void melee helm
equip void knight top
equip void knight robe
equip void gloves
maxhit
# Max hit should be ~10% higher than without void
```

---

### TEST-0809: Salve Amulet Bonus vs Undead
**Category:** Target-Specific Bonuses
**ScapeAPI Command:** `attack` (vs undead)
**Location:** Undead monsters (e.g., Ankous in Stronghold of Security)
**Requirements:** Salve amulet (ei), 99 or known attack/strength

**Steps:**
1. Record max hit without salve amulet
2. Equip salve amulet (ei) -- 20% accuracy and 20% damage vs undead
3. Record new max hit against undead
4. Test against a non-undead monster to confirm no bonus

**Expected Tick Data:**
- Salve amulet (ei): +20% melee accuracy and +20% melee damage vs undead
- Only applies to monsters with the "undead" type
- Does NOT stack with Slayer helm (use whichever is higher)
- Non-undead monsters: no bonus

**Verification:**
- Max hit increases by 20% against undead
- No increase against non-undead
- Does not stack with Slayer helm bonus

**ScapeAPI Equivalent:**
```
equip salve amulet (ei)
maxhit
# Against undead: 20% higher
# Against non-undead: normal
```

---

### TEST-0810: Slayer Helm Bonus on Task
**Category:** Target-Specific Bonuses
**ScapeAPI Command:** `task`, `maxhit`
**Location:** On a Slayer task
**Requirements:** Slayer helm (i), active Slayer task

**Steps:**
1. Get a Slayer task (e.g., Gargoyles)
2. Record max hit without Slayer helm
3. Equip Slayer helm (i)
4. Record max hit against task monster
5. Record max hit against non-task monster

**Expected Tick Data:**
- Slayer helm (i): +16.67% melee accuracy and damage on task
- Only applies against the assigned Slayer creature
- Does NOT stack with Salve amulet
- Off-task monsters: no bonus

**Verification:**
- Max hit increases by ~16.67% against assigned task creature
- No bonus against non-task monsters
- Cannot stack with Salve

**ScapeAPI Equivalent:**
```
task
equip slayer helm (i)
maxhit
# On task: ~16.67% higher
# Off task: normal
```

---

### TEST-0811: Combat Level Calculation
**Category:** Combat Level
**ScapeAPI Command:** `combat`
**Location:** Any area
**Requirements:** Known stats

**Steps:**
1. Record all combat stats: attack, strength, defence, hitpoints, prayer, ranged, magic
2. Calculate combat level using the formula
3. Compare with displayed combat level

**Expected Tick Data:**
- Base = 0.25 * (defence + hitpoints + floor(prayer / 2))
- Melee = 0.325 * (attack + strength)
- Ranged = 0.325 * floor(ranged * 3 / 2)
- Magic = 0.325 * floor(magic * 3 / 2)
- Combat level = floor(base + max(melee, ranged, magic))
- Max combat level: 126

**Verification:**
- Calculated combat level matches displayed level exactly
- ScapeAPI-AI combat command must return the correct level

**ScapeAPI Equivalent:**
```
combat
# Combat level should match manual calculation
```

---

### TEST-0812: DPS Comparison (Weapon Tiers)
**Category:** DPS Analysis
**ScapeAPI Command:** `maxhit`, `combat`
**Location:** Any area
**Requirements:** Multiple weapon tiers (bronze through rune)

**Steps:**
1. Equip bronze scimitar, record max hit and attack speed
2. Calculate DPS: hit_chance * (max_hit / 2) / (attack_speed * 0.6)
3. Equip iron scimitar, repeat
4. Continue through steel, mithril, adamant, rune

**Expected Tick Data:**
- Each tier increases max hit and accuracy
- Attack speed stays the same (4 ticks for all scimitars)
- DPS increases with each tier
- Bronze -> Iron -> Steel -> Mithril -> Adamant -> Rune

**Verification:**
- DPS curve follows equipment tier progression
- Each tier is strictly better than the previous
- ScapeAPI-AI DPS must match for each tier

**ScapeAPI Equivalent:**
```
equip bronze scimitar
maxhit
# DPS = hit_chance * (max_hit / 2) / 2.4
equip rune scimitar
maxhit
# Higher DPS
```

---

### TEST-0813: Damage Modifier Stacking Order
**Category:** Formula Order
**ScapeAPI Command:** `maxhit`
**Location:** Undead Slayer task
**Requirements:** Slayer helm (i), full void, prayer active

**Steps:**
1. Record base max hit (no bonuses)
2. Apply void bonus: base * 1.10
3. Apply slayer helm bonus: result * 1.1667
4. Apply prayer bonus (included in effective level already)
5. Verify the final max hit

**Expected Tick Data:**
- Damage modifiers apply in a specific order:
- 1. Prayer (affects effective level calculation)
- 2. Void (multiplier on effective level)
- 3. Target-specific (Slayer helm, Salve amulet) applied to max hit
- Each modifier is multiplicative, applied in order
- Rounding (floor) after each multiplication

**Verification:**
- Order of operations matters for the final max hit
- Floor after each multiplication can change the result
- ScapeAPI-AI must apply modifiers in the correct order

**ScapeAPI Equivalent:**
```
pray piety
equip void melee helm
equip slayer helm (i)
maxhit
# Max hit should match ordered calculation
```

---

### TEST-0814: Ranged Accuracy Formula
**Category:** Formula Verification
**ScapeAPI Command:** `combat` (ranged)
**Location:** Any area
**Requirements:** Known ranged level, ranged weapon, known equipment bonuses

**Steps:**
1. Effective ranged: (75 + 0) * 1.0 + 3 + 8 = 86 (accurate, no prayer/potion)
2. Equipment ranged attack bonus: +78 (rune crossbow)
3. Attack roll = 86 * (78 + 64) = 86 * 142 = 12,212
4. Compare with target defence roll
5. Calculate hit chance

**Expected Tick Data:**
- Same formula structure as melee
- Uses ranged attack bonus instead of melee bonuses
- Effective ranged uses ranged level, not attack level

**Verification:**
- Ranged attack roll uses the same formula as melee
- The ONLY difference is which stats and bonuses are used

**ScapeAPI Equivalent:**
```
equip rune crossbow
combat
# Ranged attack roll should be 12212
```

---

### TEST-0815: Magic Accuracy Formula
**Category:** Formula Verification
**ScapeAPI Command:** `combat` (magic)
**Location:** Any area
**Requirements:** Known magic level, magic equipment

**Steps:**
1. Effective magic: (75 + 0) * 1.0 + 3 + 8 = 86 (accurate)
2. Equipment magic attack bonus: +22 (mystic robes)
3. Attack roll = 86 * (22 + 64) = 86 * 86 = 7,396
4. Target magic defence roll uses: (target_magic_level * 0.7 + target_defence_level * 0.3 + 9) * (target_magic_def_bonus + 64)
5. Note: magic defence uses a BLEND of magic and defence levels

**Expected Tick Data:**
- Magic defence is unique: uses 70% magic level + 30% defence level
- This is different from melee/ranged defence (100% defence level)
- Equipment magic defence bonus still uses the target's equipment

**Verification:**
- Magic accuracy formula is identical in structure
- Magic DEFENCE formula is unique (70/30 split)
- ScapeAPI-AI must implement the 70/30 magic defence split

**ScapeAPI Equivalent:**
```
# Magic accuracy uses standard formula
# Magic DEFENCE is different: 70% magic level + 30% defence level
combat
# Verify magic accuracy calculations
```

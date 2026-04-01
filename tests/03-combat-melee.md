# Combat Melee Tests

## Overview
Melee combat in OSRS uses Attack for accuracy, Strength for damage, and Defence for damage reduction. Three melee attack styles (stab, slash, crush) interact with equipment bonuses. This file tests melee accuracy, max hits, attack styles, XP distribution, and style-specific interactions.

## Prerequisites
- 70+ Attack, Strength, Defence recommended (for full tier testing)
- Multiple weapon types: scimitar, longsword, warhammer, whip, dagger
- Various armor sets for defence testing
- Super attack, super strength potions
- Access to monsters with known stats (cows, goblins, guards, moss giants)

---

## Tests

### TEST-0301: Attack Style Selection (Accurate)
**Category:** Attack Styles
**ScapeAPI Command:** `style accurate`
**Location:** Lumbridge cows
**Requirements:** Any melee weapon

**Steps:**
1. Equip a rune scimitar
2. Set attack style to Accurate (slash)
3. Attack a cow
4. Record XP drops per hit

**Expected Tick Data:**
- XP drops in Attack skill: damage * 4
- XP drops in Hitpoints: damage * 1.33
- No Strength or Defence XP
- Accurate style adds +3 to effective attack level
- Attack animation matches slash animation for scimitar

**Verification:**
- Only Attack and Hitpoints XP gained
- XP ratio is exactly 4:1.33 (attack:hitpoints)
- ScapeAPI-AI style command changes XP distribution

**ScapeAPI Equivalent:**
```
style accurate
attack cow
skills
# Verify Attack XP increased by damage * 4
# Verify Hitpoints XP increased by damage * 1.33
```

---

### TEST-0302: Attack Style Selection (Aggressive)
**Category:** Attack Styles
**ScapeAPI Command:** `style aggressive`
**Location:** Lumbridge cows
**Requirements:** Any melee weapon

**Steps:**
1. Equip a rune scimitar
2. Set attack style to Aggressive (slash)
3. Attack a cow
4. Record XP drops per hit

**Expected Tick Data:**
- XP drops in Strength skill: damage * 4
- XP drops in Hitpoints: damage * 1.33
- No Attack or Defence XP
- Aggressive style adds +3 to effective strength level
- Higher max hit than Accurate style

**Verification:**
- Only Strength and Hitpoints XP gained
- Max hit is higher than Accurate due to +3 strength bonus

**ScapeAPI Equivalent:**
```
style aggressive
attack cow
skills
# Verify Strength XP increased
```

---

### TEST-0303: Attack Style Selection (Defensive)
**Category:** Attack Styles
**ScapeAPI Command:** `style defensive`
**Location:** Lumbridge cows
**Requirements:** Any melee weapon

**Steps:**
1. Equip a rune scimitar
2. Set attack style to Defensive (slash)
3. Attack a cow
4. Record XP drops per hit

**Expected Tick Data:**
- XP drops in Defence skill: damage * 4
- XP drops in Hitpoints: damage * 1.33
- No Attack or Strength XP
- Defensive style adds +3 to effective defence level
- Max hit is lower than Aggressive (no strength bonus)

**Verification:**
- Only Defence and Hitpoints XP gained
- Effective defence level is 3 higher than base

**ScapeAPI Equivalent:**
```
style defensive
attack cow
skills
# Verify Defence XP increased
```

---

### TEST-0304: Attack Style Selection (Controlled)
**Category:** Attack Styles
**ScapeAPI Command:** `style controlled`
**Location:** Lumbridge cows
**Requirements:** Weapon with controlled option (e.g., abyssal whip)

**Steps:**
1. Equip an abyssal whip
2. Set attack style to Controlled
3. Attack a cow
4. Record XP drops per hit

**Expected Tick Data:**
- XP split equally: damage * 1.33 to Attack, Strength, and Defence each
- XP drops in Hitpoints: damage * 1.33
- Controlled adds +1 to effective attack, strength, and defence
- Three separate XP drops per hit

**Verification:**
- All three melee skills and Hitpoints gain XP
- Each melee skill gains exactly 1/3 of the combat XP

**ScapeAPI Equivalent:**
```
style controlled
attack cow
skills
# Verify Attack, Strength, Defence all gained equal XP
```

---

### TEST-0305: Stab Attack Bonus vs Crush Defence
**Category:** Combat Triangle
**ScapeAPI Command:** `attack` with dagger
**Location:** Warriors' Guild basement (animated armor)
**Requirements:** Rune dagger, target with known defence bonuses

**Steps:**
1. Equip a rune dagger (high stab attack bonus)
2. Check the target's defence bonuses (stab vs crush vs slash)
3. Attack a monster with low stab defence
4. Record hit rate over 100 attacks

**Expected Tick Data:**
- Hit rate should be higher when stab attack is high and target stab defence is low
- Miss rate (blue hitsplat) counted per 100 attacks
- Each attack roll uses stab bonus vs target stab defence

**Verification:**
- Hit rate matches the accuracy formula for stab: effective_attack * (stab_bonus + 64) vs effective_defence * (stab_defence + 64)
- Compare with slash/crush accuracy on the same target

**ScapeAPI Equivalent:**
```
equip rune dagger
style stab
attack guard
# Record hits and misses over many attacks
```

---

### TEST-0306: Slash Attack with Scimitar
**Category:** Weapon Types
**ScapeAPI Command:** `attack` with scimitar
**Location:** Varrock guards
**Requirements:** Rune scimitar

**Steps:**
1. Equip rune scimitar
2. Set style to slash (aggressive)
3. Attack Varrock guards for 50+ hits
4. Record all hitsplat values

**Expected Tick Data:**
- Max hit based on strength level and equipment strength bonus
- Damage rolls uniformly from 0 to max hit
- Slash animation ID plays on each attack tick
- 4-tick attack speed
- Hitsplat values recorded: red for hits, blue for misses (0 damage)

**Verification:**
- Observed max hit matches calculated max hit
- Distribution of damage is approximately uniform
- No damage exceeds calculated max hit

**ScapeAPI Equivalent:**
```
equip rune scimitar
style aggressive
maxhit
attack guard
# Verify max damage observed matches maxhit output
```

---

### TEST-0307: Crush Attack with Warhammer
**Category:** Weapon Types
**ScapeAPI Command:** `attack` with warhammer
**Location:** Varrock guards
**Requirements:** Rune warhammer

**Steps:**
1. Equip rune warhammer
2. Set style to crush (aggressive)
3. Attack guards for 50+ hits
4. Record all hitsplat values and timing

**Expected Tick Data:**
- Warhammer attack speed: 6 ticks
- Higher max hit than scimitar due to higher strength bonus
- Crush animation ID
- Hit rate uses crush attack bonus vs target crush defence

**Verification:**
- 6-tick attack speed (slower than scimitar)
- Max hit is higher per hit
- DPS may be lower despite higher max hit due to slower speed

**ScapeAPI Equivalent:**
```
equip rune warhammer
style aggressive
maxhit
combat
# Verify attack speed is 6 ticks
```

---

### TEST-0308: Max Hit Calculation Verification
**Category:** Damage Formulas
**ScapeAPI Command:** `maxhit`
**Location:** Any training area
**Requirements:** Known stats, known equipment

**Steps:**
1. Record exact strength level (e.g., 75)
2. Record equipment strength bonus from worn items
3. Set style to aggressive (+3 effective strength)
4. Calculate expected max hit manually
5. Attack monsters for 200+ hits and record the highest damage

**Expected Tick Data:**
- Effective strength = (75 + 0) * 1.0 = 75, +3 (aggressive) +8 (offset) = 86
- Equipment strength bonus (e.g., rune scimitar = 44)
- Max hit = floor(0.5 + 86 * (44 + 64) / 640) = floor(0.5 + 86 * 108 / 640) = floor(0.5 + 14.5125) = 15
- Highest observed damage should be 15

**Verification:**
- Calculated max hit matches observed max hit
- No damage exceeds the calculated value
- ScapeAPI-AI maxhit command returns the same number

**ScapeAPI Equivalent:**
```
maxhit
# Output should match manual calculation
# Example output: "Your max hit is 15"
```

---

### TEST-0309: Accuracy Roll Verification
**Category:** Damage Formulas
**ScapeAPI Command:** `attack` (hit rate tracking)
**Location:** Known defence target (e.g., guard: 36 defence, +25 slash defence)
**Requirements:** Known attack level and equipment

**Steps:**
1. Record attack level, equipment attack bonus, prayer, potions
2. Calculate attack roll: effective_attack * (equipment_bonus + 64)
3. Look up target defence level and defence bonus
4. Calculate defence roll: (defence_level + 9) * (defence_bonus + 64)
5. Calculate hit chance using the formula
6. Attack the target 200+ times and record hit rate

**Expected Tick Data:**
- Hits (red hitsplats) and misses (blue hitsplats with 0 damage)
- Hit rate over 200 attacks should be within 5% of calculated hit chance

**Verification:**
- Observed hit rate ≈ calculated hit chance (within statistical margin)
- Formula: if atk_roll > def_roll: 1 - (def_roll + 2)/(2*(atk_roll + 1)), else: atk_roll/(2*(def_roll + 1))

**ScapeAPI Equivalent:**
```
attack guard
# After 200 attacks, check hit rate
# Compare with calculated accuracy
```

---

### TEST-0310: Super Attack Potion Effect on Accuracy
**Category:** Potion Effects
**ScapeAPI Command:** `drink super attack`
**Location:** Any training area
**Requirements:** Super attack potion, 75+ attack

**Steps:**
1. Record hit rate over 100 attacks without potion
2. Drink super attack potion
3. Record hit rate over 100 attacks with potion
4. Compare

**Expected Tick Data:**
- Super attack boost: floor(level * 0.15) + 5
- At 75 attack: boost = floor(11.25) + 5 = 16, boosted to 91
- Hit rate should noticeably increase
- Potion effect applies immediately on drink tick

**Verification:**
- Boosted attack level matches formula
- Hit rate increase is consistent with the accuracy formula change
- ScapeAPI-AI potion effect matches

**ScapeAPI Equivalent:**
```
drink super attack
skills
# Verify attack level is boosted
maxhit
# Max hit unchanged (attack affects accuracy, not damage)
```

---

### TEST-0311: Super Strength Potion Effect on Max Hit
**Category:** Potion Effects
**ScapeAPI Command:** `drink super strength`
**Location:** Any training area
**Requirements:** Super strength potion, 75+ strength

**Steps:**
1. Record max hit without potion
2. Drink super strength potion
3. Calculate new max hit
4. Attack 200+ times and confirm new max hit

**Expected Tick Data:**
- Super strength boost: floor(level * 0.15) + 5
- At 75 strength: boost = floor(11.25) + 5 = 16, boosted to 91
- Max hit increases significantly
- Highest observed damage should match new calculated max hit

**Verification:**
- Max hit increases by the expected amount
- Formula: effective_strength with boosted level recalculates max hit

**ScapeAPI Equivalent:**
```
drink super strength
skills
maxhit
# Max hit should be higher than before potion
```

---

### TEST-0312: Melee Attack vs High Defence Target
**Category:** Accuracy Testing
**ScapeAPI Command:** `attack`
**Location:** Rune dragon or similar high-defence monster
**Requirements:** High attack level and gear

**Steps:**
1. Attack a high-defence target
2. Record hits and misses over 100+ attacks
3. Note the low hit rate

**Expected Tick Data:**
- Many blue hitsplats (misses)
- Hit rate significantly lower than against low-defence targets
- When hits land, damage is still 0 to max hit (uniform)
- Defence does not reduce damage, only hit chance

**Verification:**
- Defence reduces hit chance but NOT damage per hit
- Every successful hit still rolls 0 to max hit uniformly
- This is a common misconception -- defence is accuracy-only

**ScapeAPI Equivalent:**
```
attack rune dragon
# Observe low hit rate
# When hits land, damage is still 0 to max hit
```

---

### TEST-0313: Abyssal Whip Attack Speeds and Styles
**Category:** Weapon-Specific
**ScapeAPI Command:** `equip abyssal whip`, `style`
**Location:** Any training area
**Requirements:** Abyssal whip, 70 Attack

**Steps:**
1. Equip abyssal whip
2. Test each attack style: Flick (accurate/slash), Lash (controlled/slash), Deflect (defensive/slash)
3. Record XP distribution and attack speed for each

**Expected Tick Data:**
- Attack speed: 4 ticks for all styles
- Flick: Attack + Hitpoints XP
- Lash: Attack + Strength + Defence + Hitpoints XP (shared)
- Deflect: Defence + Hitpoints XP
- No pure strength training option on whip

**Verification:**
- Whip has no aggressive/strength-only option
- This is why many players use other weapons for strength training
- ScapeAPI-AI must reflect weapon-specific style availability

**ScapeAPI Equivalent:**
```
equip abyssal whip
style accurate
attack monster
skills
style controlled
attack monster
skills
style defensive
attack monster
skills
```

---

### TEST-0314: Two-Handed Weapon Equipping
**Category:** Equipment Mechanics
**ScapeAPI Command:** `equip godsword`
**Location:** Any area
**Requirements:** Any godsword (two-handed), shield currently equipped

**Steps:**
1. Equip a shield in the shield slot
2. Equip a godsword (two-handed weapon)
3. Observe shield is automatically unequipped
4. Record inventory changes

**Expected Tick Data:**
- On equip tick: godsword appears in weapon slot
- Shield is removed from shield slot on the same tick
- Shield appears in inventory on the same tick
- If inventory is full, cannot equip the two-handed weapon (need 1 free slot for shield)

**Verification:**
- Two-handed weapons clear the shield slot
- Shield goes to inventory
- Full inventory blocks the equip

**ScapeAPI Equivalent:**
```
equip dragon defender
equip armadyl godsword
equipment
inventory
# Shield should be in inventory
# Godsword in weapon slot, shield slot empty
```

---

### TEST-0315: Combat XP Per Damage Dealt
**Category:** XP Verification
**ScapeAPI Command:** `skills`
**Location:** Any training area
**Requirements:** Any melee weapon

**Steps:**
1. Record current Attack XP (or Strength/Defence depending on style)
2. Record current Hitpoints XP
3. Attack and kill several monsters, recording each damage dealt
4. Sum total damage dealt
5. Check new XP values

**Expected Tick Data:**
- Combat XP gained = total damage * 4 (for the trained skill)
- Hitpoints XP gained = total damage * 1.33
- XP drops match per hit: each hit grants damage * 4 to combat skill and damage * 1.33 to hitpoints
- Zero-damage hits (misses) grant no XP

**Verification:**
- Total XP matches total damage * multiplier
- Misses grant zero XP
- Controlled style splits combat XP three ways: damage * 1.33 to each

**ScapeAPI Equivalent:**
```
skills
style accurate
attack cow
# Kill several cows
skills
# Calculate: (new_attack_xp - old_attack_xp) / 4 = total damage dealt
```

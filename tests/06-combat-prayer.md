# Combat Prayer Tests

## Overview
Prayer provides passive combat bonuses, overhead protection, and offensive/defensive buffs. Prayer points drain over time when prayers are active. This file tests prayer activation timing, drain rates, protection mechanics, and prayer interaction with combat.

## Prerequisites
- 70+ Prayer recommended (for Piety)
- Prayer potions and super restores
- Access to all three protection prayers (43+ Prayer)
- Dragon bones for testing prayer training
- Various altar types for testing XP bonuses

---

## Tests

### TEST-0601: Prayer Activation Tick Timing
**Category:** Activation
**ScapeAPI Command:** `pray protect from melee`
**Location:** In combat with a melee NPC
**Requirements:** 43+ Prayer

**Steps:**
1. Stand adjacent to a melee-attacking NPC
2. Wait for the NPC attack animation to begin
3. Activate Protect from Melee on the same tick
4. Record whether the prayer blocked the incoming hit

**Expected Tick Data:**
- Prayer must be active BEFORE the damage calculation tick
- Tick processing order: player input (priority 1) -> combat calc (priority 3) -> prayer check (priority 4)
- If activated on the same tick as the hit, protection applies (input registered before calc)
- Prayer icon appears over player head on activation tick

**Verification:**
- Prayer activation is processed before damage on the same tick
- Protection reduces damage by 100% in PvM (40% in PvP)
- ScapeAPI-AI must process prayer before damage

**ScapeAPI Equivalent:**
```
pray protect from melee
# Damage from melee attacks should be 0
hp
```

---

### TEST-0602: Protection Prayer Damage Reduction (PvM)
**Category:** Protection
**ScapeAPI Command:** `pray protect from melee`
**Location:** Moss giants or similar
**Requirements:** 43+ Prayer

**Steps:**
1. Record damage taken from 50 hits WITHOUT protection prayer
2. Activate Protect from Melee
3. Record damage from 50 hits WITH protection prayer
4. Compare

**Expected Tick Data:**
- Without protection: normal damage (0 to NPC max hit)
- With protection in PvM: all damage reduced to 0
- Blue hitsplat (0) on every protected hit
- Prayer drain occurs each tick the prayer is active

**Verification:**
- 100% damage reduction from the correct protection prayer in PvM
- Protection only works against the matching style (melee/ranged/magic)
- Wrong protection prayer provides zero reduction

**ScapeAPI Equivalent:**
```
pray protect from melee
attack moss giant
hp
# HP should not decrease from melee attacks
```

---

### TEST-0603: Prayer Drain Rate
**Category:** Drain Mechanics
**ScapeAPI Command:** `pray`, `skills`
**Location:** Any area
**Requirements:** Prayer potions, known prayer bonus

**Steps:**
1. Record prayer points and prayer bonus from equipment
2. Activate a single prayer (e.g., Protect from Melee, drain rate 1 point/tick at +0 bonus)
3. Record prayer points every 10 ticks
4. Calculate drain rate

**Expected Tick Data:**
- Base drain rate per prayer defined in game data
- Actual drain: drain_per_tick / (1 + prayer_bonus / 30)
- Higher prayer bonus = slower drain
- At +30 prayer bonus, drain rate is halved
- Prayer deactivates when points reach 0

**Verification:**
- Drain rate matches formula
- Prayer bonus reduces drain proportionally
- Multiple active prayers drain simultaneously (additive drain rates)

**ScapeAPI Equivalent:**
```
pray protect from melee
skills
# Wait 60 ticks
skills
# Calculate prayer points lost vs expected drain rate
```

---

### TEST-0604: Multiple Prayer Stacking
**Category:** Stacking
**ScapeAPI Command:** `pray`
**Location:** Any area
**Requirements:** 70+ Prayer (for Piety)

**Steps:**
1. Activate Protect from Melee
2. Also activate Piety
3. Record combined drain rate
4. Verify both effects apply simultaneously

**Expected Tick Data:**
- Both prayers active simultaneously
- Drain rates are additive: Protect from Melee drain + Piety drain
- Piety provides: +20% attack, +23% strength, +25% defence
- Protection still blocks 100% of melee damage
- Combined drain is significantly higher than either alone

**Verification:**
- Multiple prayers can be active at once
- Drain rates stack additively
- Cannot activate two protection prayers simultaneously (overhead limit of 1)

**ScapeAPI Equivalent:**
```
pray protect from melee
pray piety
skills
# Both prayers active
# Drain rate is sum of both
```

---

### TEST-0605: Overhead Prayer Mutual Exclusion
**Category:** Overhead Prayers
**ScapeAPI Command:** `pray`
**Location:** Any area
**Requirements:** 43+ Prayer

**Steps:**
1. Activate Protect from Melee (overhead prayer)
2. Then activate Protect from Missiles (also overhead)
3. Record which prayer is active

**Expected Tick Data:**
- Only one overhead prayer can be active at a time
- Activating Protect from Missiles deactivates Protect from Melee
- The switch happens on the same tick
- Non-overhead prayers (Piety, etc.) are NOT affected by overhead switches

**Verification:**
- Overhead prayers are mutually exclusive
- Switching is instant (same tick)
- Non-overhead prayers remain active during overhead switch

**ScapeAPI Equivalent:**
```
pray protect from melee
pray protect from missiles
# Only Protect from Missiles should be active
# Protect from Melee should be off
```

---

### TEST-0606: Prayer Potion Restoration
**Category:** Restoration
**ScapeAPI Command:** `drink prayer potion`
**Location:** Any area
**Requirements:** Prayer potion, prayer points below max

**Steps:**
1. Drain prayer to about 20 points
2. Record prayer level
3. Drink a prayer potion dose
4. Record new prayer points

**Expected Tick Data:**
- Prayer potion restore: floor(prayer_level * 0.25) + 7
- At 70 prayer: restores floor(17.5) + 7 = 24 points
- Cannot exceed max prayer points
- Restore applies on the drink tick
- 3-tick delay after drinking

**Verification:**
- Restoration amount matches formula
- Does not exceed max prayer points
- Formula uses PRAYER LEVEL, not current points

**ScapeAPI Equivalent:**
```
skills
# Note prayer points
drink prayer potion
skills
# Verify prayer points increased by correct amount
```

---

### TEST-0607: Super Restore Potion
**Category:** Restoration
**ScapeAPI Command:** `drink super restore`
**Location:** Any area
**Requirements:** Super restore potion, reduced stats

**Steps:**
1. Lower some combat stats (get hit by a stat-draining monster)
2. Record all reduced stats
3. Drink a super restore
4. Record restored stats

**Expected Tick Data:**
- Super restore: floor(prayer_level * 0.25) + 8 prayer points restored
- Also restores all reduced stats by floor(stat_level * 0.25) + 8
- Does not restore Hitpoints
- Does not boost stats above base level
- Restores prayer AND reduced combat stats

**Verification:**
- Prayer restoration slightly higher than prayer potion (+1)
- All drained stats restored (attack, strength, defence, magic, ranged)
- Cannot boost above base level with super restore

**ScapeAPI Equivalent:**
```
drink super restore
skills
# Verify prayer and combat stats restored
```

---

### TEST-0608: Smite Prayer (Prayer Point Drain)
**Category:** Offensive Prayers
**ScapeAPI Command:** `pray smite`
**Location:** PvP scenario or Duel Arena
**Requirements:** 52 Prayer, a willing PvP partner

**Steps:**
1. Activate Smite prayer
2. Attack another player
3. Record opponent's prayer point loss per hit

**Expected Tick Data:**
- Smite drains opponent prayer by 1 point per 4 damage dealt
- A hit of 20 drains 5 prayer points
- Rounds down: a hit of 3 drains 0 prayer points
- Only works in PvP
- Stacks with your own prayer drain (Smite has its own drain cost)

**Verification:**
- Drain amount = floor(damage / 4)
- Only drains prayer, not HP
- Works alongside protection prayers (you can protect + smite)

**ScapeAPI Equivalent:**
```
pray smite
attack player
# Opponent prayer should decrease by floor(damage / 4) per hit
```

---

### TEST-0609: Piety Stat Boosts
**Category:** Stat Prayers
**ScapeAPI Command:** `pray piety`
**Location:** Any combat area
**Requirements:** 70 Prayer, 70 Defence, King's Ransom quest complete

**Steps:**
1. Record base attack, strength, defence levels
2. Activate Piety
3. Check effective levels (via max hit and accuracy changes)
4. Record max hit before and after Piety

**Expected Tick Data:**
- Piety: +20% attack, +23% strength, +25% defence
- Effective attack = floor(base_attack * 1.20)
- Effective strength = floor(base_strength * 1.23)
- Max hit increases due to strength boost
- Accuracy increases due to attack boost
- High prayer drain rate

**Verification:**
- Max hit increase matches 23% strength multiplier in formula
- Accuracy increase matches 20% attack multiplier
- Piety is the strongest melee prayer in OSRS

**ScapeAPI Equivalent:**
```
maxhit
pray piety
maxhit
# Max hit should be higher with Piety
```

---

### TEST-0610: Eagle Eye (Ranged Prayer)
**Category:** Stat Prayers
**ScapeAPI Command:** `pray eagle eye`
**Location:** Any combat area
**Requirements:** 44 Prayer, ranged weapon

**Steps:**
1. Record ranged level
2. Activate Eagle Eye (+15% ranged accuracy and damage)
3. Check max hit change

**Expected Tick Data:**
- Eagle Eye: +15% ranged accuracy, +15% ranged strength
- Effective ranged = floor(base_ranged * 1.15) for accuracy
- Max hit increases by 15% of the ranged component
- Moderate prayer drain rate

**Verification:**
- Ranged max hit increases with Eagle Eye
- Accuracy improves by 15%
- Cannot stack with Rigour (mutually exclusive)

**ScapeAPI Equivalent:**
```
maxhit
pray eagle eye
maxhit
# Ranged max hit should increase
```

---

### TEST-0611: Bone Burying for Prayer XP
**Category:** Prayer Training
**ScapeAPI Command:** `bury`
**Location:** Any area
**Requirements:** Various bones in inventory

**Steps:**
1. Record Prayer XP
2. Bury a regular bone (4.5 XP)
3. Bury a big bone (15 XP)
4. Bury a dragon bone (72 XP)
5. Record new Prayer XP

**Expected Tick Data:**
- Bury animation: 3 ticks
- XP granted on the bury tick
- Bone removed from inventory
- Regular bone: 4.5 XP
- Big bone: 15 XP
- Dragon bone: 72 XP
- Superior dragon bone: 150 XP

**Verification:**
- XP amounts are exact
- 3-tick delay between consecutive buries
- Each bone type has a fixed XP value

**ScapeAPI Equivalent:**
```
bury bones
skills
# Verify Prayer XP increased by 4.5
bury big bones
skills
# Verify Prayer XP increased by 15
bury dragon bones
skills
# Verify Prayer XP increased by 72
```

---

### TEST-0612: Gilded Altar Prayer XP Bonus
**Category:** Prayer Training
**ScapeAPI Command:** `bury` (at altar)
**Location:** Player-owned house with gilded altar (2 burners lit)
**Requirements:** Dragon bones, marrentills for burners, gilded altar in POH

**Steps:**
1. Light both incense burners at the gilded altar
2. Use dragon bones on the altar
3. Record XP granted vs burying normally

**Expected Tick Data:**
- Gilded altar with 2 burners lit: 350% base XP
- Dragon bone on altar: 72 * 3.5 = 252 XP
- Compared to burying: 72 XP (normal)
- Altar animation plays per bone
- ~4 ticks per bone offered

**Verification:**
- XP is exactly 350% of base bury value with 2 burners
- 300% with 1 burner, 250% with 0 burners (on gilded altar)
- ScapeAPI-AI altar bonus must match

**ScapeAPI Equivalent:**
```
house
# Navigate to altar
bury dragon bones
skills
# Verify XP is 252 (72 * 3.5)
```

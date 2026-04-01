# XP System Tests

## Overview
OSRS uses a specific XP curve formula that determines XP required per level. XP drops are granted for actions (combat, skilling) and are always exact values. This file tests the XP curve, level thresholds, XP drop mechanics, and virtual levels.

## Prerequisites
- Access to skills at various levels
- Knowledge of exact XP values for specific actions
- A way to track XP precisely (XP tracker plugin)

---

## Tests

### TEST-1401: XP Curve Formula (Level Thresholds)
**Category:** XP Math
**ScapeAPI Command:** `skills`
**Location:** Any area
**Requirements:** None

**Steps:**
1. Verify XP required for specific levels
2. Cross-reference with the XP table

**Expected Tick Data:**
- Level 2: 83 XP
- Level 10: 1,154 XP
- Level 20: 4,470 XP
- Level 30: 13,363 XP
- Level 40: 37,224 XP
- Level 50: 101,333 XP
- Level 60: 273,742 XP
- Level 70: 737,627 XP
- Level 80: 1,986,068 XP
- Level 90: 5,346,332 XP
- Level 92: 6,517,253 XP (half of 99)
- Level 99: 13,034,431 XP

**Verification:**
- Each level threshold matches the OSRS XP table exactly
- Level 92 is the halfway point to 99 (by XP)
- Formula: sum from i=1 to L-1 of floor(i + 300 * 2^(i/7)) / 4

**ScapeAPI Equivalent:**
```
skills
# Verify XP matches expected level thresholds
```

---

### TEST-1402: XP Drop Display Timing
**Category:** XP Drops
**ScapeAPI Command:** `skills`
**Location:** Any combat or skilling area
**Requirements:** Any activity that grants XP

**Steps:**
1. Perform a mining action (mine a rock)
2. Record the tick the XP drop appears
3. Verify it matches the tick the action completed

**Expected Tick Data:**
- XP drop appears on the same tick as the successful action
- Mining: XP drop on the tick the ore enters inventory
- Combat: XP drop on the tick the hitsplat appears
- XP drop floats upward from the player (visual only)

**Verification:**
- XP drop tick matches action completion tick exactly
- No delay between action and XP award

**ScapeAPI Equivalent:**
```
mine tin ore
skills
# XP should increase on the mine tick
```

---

### TEST-1403: Fractional XP Tracking
**Category:** XP Precision
**ScapeAPI Command:** `skills`
**Location:** Any area
**Requirements:** Activities with fractional XP (e.g., Hitpoints 1.33 per damage)

**Steps:**
1. Record Hitpoints XP (exact value with decimals if possible)
2. Deal exactly 1 damage
3. Record new Hitpoints XP
4. Verify 1.33 XP gained

**Expected Tick Data:**
- Internal XP is tracked as a fraction (1.33, 6.3, etc.)
- XP display may round down to nearest integer
- Fractional XP accumulates: 1.33 + 1.33 + 1.33 = 3.99
- After 3 hits of 1 damage: 3 XP displayed (floor of 3.99)
- After 4 hits: 5 XP displayed (floor of 5.32)

**Verification:**
- Internal fractional tracking is correct
- Displayed XP is the floor of internal XP
- Accumulated fractions eventually round up

**ScapeAPI Equivalent:**
```
skills
# Deal 1 damage
skills
# Hitpoints XP increased by 1.33 internally
```

---

### TEST-1404: Level Up Notification
**Category:** Level Events
**ScapeAPI Command:** `skills`
**Location:** Any area
**Requirements:** Close to leveling up in any skill

**Steps:**
1. Get within a few XP of a level up
2. Perform the action that gives enough XP to level
3. Record the level up notification tick

**Expected Tick Data:**
- Level up occurs on the same tick XP crosses the threshold
- Fireworks animation plays above the player
- Chat message: "Congratulations, you just advanced a [skill] level!"
- Level up dialog shows new unlocks
- All level-dependent mechanics update immediately

**Verification:**
- Level change is instantaneous with XP threshold crossing
- No delay between XP gain and level increase
- New level applies to all calculations from the next tick

**ScapeAPI Equivalent:**
```
skills
# XP close to next level
mine iron ore
skills
# Level should have increased
```

---

### TEST-1405: Total Level Calculation
**Category:** Total Level
**ScapeAPI Command:** `skills`
**Location:** Any area
**Requirements:** Multiple skills at various levels

**Steps:**
1. Record all 23 skill levels
2. Sum them
3. Verify total level display

**Expected Tick Data:**
- Total level = sum of all 23 skill levels
- Minimum total: 32 (all skills at 1, except Hitpoints at 10)
- Maximum total: 2277 (all 23 skills at 99)
- Total level updates instantly when any skill levels up

**Verification:**
- Total is exact sum of all individual levels
- Updates in real time

**ScapeAPI Equivalent:**
```
skills
# Total level shown
# Sum of all 23 skills
```

---

### TEST-1406: Combat Level from Stats
**Category:** Combat Level
**ScapeAPI Command:** `combat`
**Location:** Any area
**Requirements:** Known combat stats

**Steps:**
1. Record: Attack 75, Strength 80, Defence 70, Hitpoints 75, Prayer 52, Ranged 60, Magic 65
2. Calculate: base = 0.25 * (70 + 75 + floor(52/2)) = 0.25 * (70 + 75 + 26) = 0.25 * 171 = 42.75
3. Melee = 0.325 * (75 + 80) = 50.375
4. Ranged = 0.325 * floor(60 * 1.5) = 0.325 * 90 = 29.25
5. Magic = 0.325 * floor(65 * 1.5) = 0.325 * 97 = 31.525
6. Combat = floor(42.75 + max(50.375, 29.25, 31.525)) = floor(93.125) = 93

**Expected Tick Data:**
- Combat level: 93
- Melee-based (melee contribution is highest)

**Verification:**
- Combat level matches formula exactly
- ScapeAPI-AI combat command shows correct level

**ScapeAPI Equivalent:**
```
combat
# Output: Combat level 93
```

---

### TEST-1407: XP Lamp Application
**Category:** XP Sources
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** XP lamp (from quests, random events, or Diaries)

**Steps:**
1. Obtain an XP lamp
2. Use it on a skill
3. Record XP granted

**Expected Tick Data:**
- Antique lamp (various): XP = level * multiplier
- Small lamp: level * 10
- Medium lamp: level * 30
- Large lamp: level * 100
- XP applied instantly on selection
- Can choose any skill (some lamps restricted)

**Verification:**
- XP amount matches level * multiplier
- Uses current level at time of use
- Cannot use on locked/unavailable skills

**ScapeAPI Equivalent:**
```
# Use XP lamp on Mining at level 60
# XP gained: 60 * multiplier
skills
```

---

### TEST-1408: Bonus XP from Outfits
**Category:** XP Modifiers
**ScapeAPI Command:** `skills`
**Location:** Mining area
**Requirements:** Prospector outfit, known Mining level

**Steps:**
1. Mine 10 iron ores without outfit: 35 * 10 = 350 XP
2. Equip full prospector outfit (+2.5%)
3. Mine 10 iron ores: 35 * 1.025 * 10 = 358.75 XP (tracks internally)
4. Verify

**Expected Tick Data:**
- Full outfit: +2.5% XP per action
- Each piece gives partial bonus, set bonus for all pieces
- Bonus XP is applied per action (not at the end)
- Fractional XP tracked internally

**Verification:**
- XP per action with outfit > without outfit
- Difference is exactly 2.5%

**ScapeAPI Equivalent:**
```
equip prospector helmet
equip prospector jacket
equip prospector legs
equip prospector boots
mine iron ore
skills
# XP should be 35 * 1.025 = 35.875 per ore
```

---

### TEST-1409: Virtual Levels (Post-99 XP Tracking)
**Category:** Virtual Levels
**ScapeAPI Command:** `skills`
**Location:** Any area
**Requirements:** 99 in a skill, XP beyond 13,034,431

**Steps:**
1. Have 99 in a skill
2. Continue gaining XP beyond 13,034,431
3. Check if virtual level is tracked (e.g., at 15,000,000 XP = virtual level 100)

**Expected Tick Data:**
- Max level displayed: 99 (no gameplay effect past 99)
- XP continues to accumulate up to 200,000,000 (200M cap)
- Virtual levels exist in the XP table but have no gameplay effect
- Some players track virtual levels for prestige

**Verification:**
- XP tracking continues past 99
- No gameplay changes past 99 (same max hit, same success rates)
- 200M XP cap per skill

**ScapeAPI Equivalent:**
```
skills
# Level shows 99
# XP continues to accumulate
# No gameplay change past 99
```

---

### TEST-1410: XP Counter Reset and Session Tracking
**Category:** XP Tracking
**ScapeAPI Command:** `skills`
**Location:** Any area
**Requirements:** None

**Steps:**
1. Note total XP in a skill
2. Perform 10 actions with known XP
3. Calculate expected XP gain
4. Verify actual XP matches expected

**Expected Tick Data:**
- XP gain per session = sum of all individual XP drops
- No XP is lost or gained without an action
- Session XP tracker should match sum of all recorded drops
- Total XP only goes up (cannot lose XP in OSRS)

**Verification:**
- Sum of individual XP drops matches total XP gained
- No discrepancies between drop-level and total tracking
- XP is monotonically increasing

**ScapeAPI Equivalent:**
```
skills
# Record XP
# Perform actions
skills
# XP difference = sum of all actions
```

---

### TEST-1411: XP Drop for Zero Damage Hit (Miss)
**Category:** XP Edge Cases
**ScapeAPI Command:** `skills`
**Location:** Any combat area
**Requirements:** Any weapon

**Steps:**
1. Record XP before attacking
2. Attack a monster and observe a miss (blue hitsplat, 0 damage)
3. Record XP after the miss

**Expected Tick Data:**
- Miss (blue hitsplat): 0 damage dealt
- No combat XP granted for a miss
- No Hitpoints XP granted for a miss
- Only successful hits (damage > 0) grant XP
- Splash in magic: grants base spell XP but no damage XP

**Verification:**
- 0 XP from melee/ranged misses
- Magic splash: base spell XP only (no damage component)

**ScapeAPI Equivalent:**
```
skills
attack cow
# Miss (0 damage)
skills
# No XP change (melee/ranged miss)
```

---

### TEST-1412: XP Cap (200 Million)
**Category:** XP Limits
**ScapeAPI Command:** `skills`
**Location:** Any area
**Requirements:** Very high XP in a skill (near 200M)

**Steps:**
1. Gain XP in a skill approaching 200,000,000
2. Attempt to gain XP past the cap
3. Record whether XP increases

**Expected Tick Data:**
- Maximum XP per skill: 200,000,000 (200M)
- At 200M: no more XP can be gained
- Actions still function but grant 0 XP
- Total XP across all skills: max 4,600,000,000 (23 skills * 200M)

**Verification:**
- XP does not exceed 200,000,000
- Actions still complete (just no XP)

**ScapeAPI Equivalent:**
```
skills
# At 200M XP: no further XP gain
# Actions still work
```

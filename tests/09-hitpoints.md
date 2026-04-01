# Hitpoints Tests

## Overview
Hitpoints governs health, healing, and survival. HP starts at 10, scales to 99 (990 LP in some systems). Damage reduces HP; food, potions, and spells restore it. Death occurs when HP reaches 0. This file tests HP mechanics, healing sources, damage types, and the death trigger.

## Prerequisites
- Various food types (shrimp through anglerfish)
- Prayer points for Redemption testing
- Poison/venom source (poisoned monster or weapon)
- Access to areas where you can safely die

---

## Tests

### TEST-0901: Base HP at Level 10
**Category:** HP Basics
**ScapeAPI Command:** `hp`
**Location:** Tutorial Island (new account) or any area
**Requirements:** 10 Hitpoints (default starting level)

**Steps:**
1. Create a new character or use one with 10 Hitpoints
2. Check max HP
3. Confirm HP display

**Expected Tick Data:**
- Max HP = Hitpoints level = 10
- Displayed as 10/10
- HP bar is green at full
- Each Hitpoints level = 1 max HP

**Verification:**
- Max HP equals Hitpoints level exactly
- ScapeAPI-AI hp command shows current/max

**ScapeAPI Equivalent:**
```
hp
# Output: 10/10
```

---

### TEST-0902: HP Regeneration (Natural Healing)
**Category:** Regeneration
**ScapeAPI Command:** `hp`
**Location:** Any safe area
**Requirements:** HP below max

**Steps:**
1. Take some damage to reduce HP below max
2. Stand still and record HP every tick
3. Time how long to regenerate 1 HP

**Expected Tick Data:**
- Natural HP regen: 1 HP per 100 ticks (60 seconds)
- Regen occurs passively while not in combat
- Hitpoints cape perk: doubles regen rate (1 HP per 50 ticks)
- Regen bracelet: doubles regen rate (stacks with cape for 1 per 25 ticks)

**Verification:**
- Exactly 1 HP per 100 ticks without boosts
- ScapeAPI-AI must implement passive HP regen

**ScapeAPI Equivalent:**
```
hp
# Wait 100 ticks
hp
# HP should be 1 higher
```

---

### TEST-0903: Food Healing Amounts
**Category:** Healing
**ScapeAPI Command:** `eat`
**Location:** Any area
**Requirements:** Various food items

**Steps:**
1. Lower HP to at least 20 below max
2. Eat shrimp (heals 3)
3. Record HP change
4. Eat lobster (heals 12)
5. Eat shark (heals 20)
6. Eat anglerfish (heals 22, can overheal)

**Expected Tick Data:**
- Shrimp: +3 HP, capped at max
- Lobster: +12 HP, capped at max
- Shark: +20 HP, capped at max
- Anglerfish: +22 HP, can EXCEED max HP (overheal)
- Eat animation: 3 ticks delay
- Food consumed (removed from inventory) on eat tick
- Healing applies on eat tick

**Verification:**
- Each food heals exact amount
- Cannot exceed max HP (except anglerfish and brew)
- Anglerfish overheal amount depends on Hitpoints level

**ScapeAPI Equivalent:**
```
eat shrimp
hp
# HP +3
eat lobster
hp
# HP +12
eat shark
hp
# HP +20
eat anglerfish
hp
# HP +22 (may exceed max)
```

---

### TEST-0904: Saradomin Brew Healing and Stat Changes
**Category:** Healing
**ScapeAPI Command:** `drink saradomin brew`
**Location:** Any area
**Requirements:** Saradomin brew, 99 HP recommended

**Steps:**
1. Record all stats
2. Drink a Saradomin brew dose
3. Record all stat changes

**Expected Tick Data:**
- Heals: floor(HP_level * 0.15) + 2 per dose
- At 99 HP: heals floor(14.85) + 2 = 16 HP
- Boosts Defence by floor(def_level * 0.2) + 2
- Reduces Attack, Strength, Magic, Ranged by floor(level * 0.1) + 2
- Can boost HP above max (overheal)
- 3-tick drink delay

**Verification:**
- Healing amount matches formula
- Defence boost matches formula
- Other stats reduced by correct amounts
- Overheal possible (HP can exceed max by brew amount)

**ScapeAPI Equivalent:**
```
drink saradomin brew
hp
skills
# HP increased, Defence boosted, Attack/Str/Magic/Ranged reduced
```

---

### TEST-0905: Poison Damage Over Time
**Category:** Damage Types
**ScapeAPI Command:** `hp`
**Location:** Any area with poison monsters (cave crawlers, kalphites)
**Requirements:** No antipoison

**Steps:**
1. Get poisoned by a monster
2. Record HP every 30 ticks (18 seconds -- poison damage interval)
3. Track poison damage values as they decrease

**Expected Tick Data:**
- Poison damage starts at a value based on the source (e.g., 6 for cave crawlers)
- Damage ticks every 30 ticks (18 seconds)
- Damage decreases by 1 every 4 hits: 6, 6, 6, 6, 5, 5, 5, 5, 4...
- Green hitsplat indicates poison damage
- Poison ends when damage reaches 0

**Verification:**
- Poison ticks every 30 ticks exactly
- Damage pattern: stays same for 4 hits, then decreases by 1
- Green hitsplat on each poison tick

**ScapeAPI Equivalent:**
```
hp
# Get poisoned
# Wait 30 ticks
hp
# HP reduced by poison amount
# Poison damage shown in combat log
```

---

### TEST-0906: Venom Damage (Escalating)
**Category:** Damage Types
**ScapeAPI Command:** `hp`
**Location:** Zulrah or any venom-applying monster
**Requirements:** No anti-venom

**Steps:**
1. Get envenomed by a venom source
2. Record HP every 30 ticks
3. Track damage escalation

**Expected Tick Data:**
- Venom starts at 6 damage
- Increases by 2 every tick: 6, 8, 10, 12, 14, 16, 18, 20 (capped at 20)
- Dark green hitsplat
- Ticks every 30 ticks (18 seconds)
- Much more dangerous than poison

**Verification:**
- Venom damage increases by 2 each tick (not decreasing like poison)
- Caps at 20 damage per tick
- Anti-venom cures it; antipoison does NOT cure venom

**ScapeAPI Equivalent:**
```
hp
# Get envenomed
# Damage: 6, 8, 10, 12... up to 20
# Each tick 30 ticks apart
```

---

### TEST-0907: Redemption Prayer Auto-Heal
**Category:** Prayer Interaction
**ScapeAPI Command:** `pray redemption`
**Location:** In combat
**Requirements:** 49 Prayer, some prayer points, HP below 10%

**Steps:**
1. Activate Redemption prayer
2. Take damage that brings HP below 10% max
3. Record the auto-heal trigger

**Expected Tick Data:**
- Redemption triggers when HP drops to or below 10% of max
- Heals: floor(prayer_level * 0.25) HP
- Consumes ALL remaining prayer points
- Prayer deactivates after trigger
- At 70 prayer: heals 17 HP, costs all prayer points

**Verification:**
- Trigger threshold: exactly 10% of max HP
- Heal amount: floor(prayer_level * 0.25)
- All prayer points consumed on trigger

**ScapeAPI Equivalent:**
```
pray redemption
# Take damage to below 10% HP
hp
# Should auto-heal, prayer points to 0
```

---

### TEST-0908: Death at 0 HP
**Category:** Death Mechanics
**ScapeAPI Command:** `hp`
**Location:** Any dangerous area
**Requirements:** Expendable items

**Steps:**
1. Allow HP to reach 0
2. Record the tick of death
3. Record death animation, respawn location, and item behavior

**Expected Tick Data:**
- Death occurs when HP reaches 0 (at death check in tick processing)
- Death animation plays (specific animation ID)
- Items follow death mechanic rules (gravestone, item loss, etc.)
- Player respawns at designated location after a delay
- Stats restored to base on respawn

**Verification:**
- Death triggers at exactly 0 HP
- Death check is priority 9 in tick processing
- If healing (priority 6) brings HP above 0 before death check, player survives (tick eating)

**ScapeAPI Equivalent:**
```
hp
# HP at 0
# Death occurs
# Respawn at spawn point
pos
```

---

### TEST-0909: Tick Eating (Surviving Lethal Damage)
**Category:** Advanced Mechanics
**ScapeAPI Command:** `eat` on same tick as lethal hit
**Location:** In combat
**Requirements:** Food, being attacked

**Steps:**
1. Lower HP to a value where the next hit could be lethal (e.g., 5 HP, monster max hit 15)
2. Eat food on the same tick as the incoming hit
3. Record whether you survive

**Expected Tick Data:**
- Tick processing order: healing (6) before death check (9)
- If you eat on the same tick as lethal damage: food heals first, then damage applies, then death check
- If food + current HP > damage: you survive
- Example: 5 HP, eat shark (+20 = 25 HP), take 15 damage = 10 HP remaining, survive
- This only works because healing processes before death check

**Verification:**
- Eating on the same tick as lethal damage allows survival
- This is a fundamental property of the tick processing order
- ScapeAPI-AI must process healing before death check

**ScapeAPI Equivalent:**
```
# HP at 5, shark heals 20, incoming hit 15
eat shark
hp
# Should be 10 HP (5 + 20 - 15)
# Survived because heal processed before death check
```

---

### TEST-0910: Hitpoints XP from All Combat Styles
**Category:** XP
**ScapeAPI Command:** `skills`
**Location:** Any combat area
**Requirements:** Any combat method

**Steps:**
1. Record Hitpoints XP
2. Deal damage using melee (any style)
3. Record Hitpoints XP change
4. Deal damage using ranged
5. Deal damage using magic
6. Verify Hitpoints XP from all sources

**Expected Tick Data:**
- All combat styles grant Hitpoints XP: damage * 1.33
- Melee: damage * 4 to combat skill + damage * 1.33 to HP
- Ranged: same ratio
- Magic: base_spell_xp + damage * 2 to Magic, damage * 1.33 to HP
- Hitpoints XP is always granted regardless of style

**Verification:**
- Hitpoints XP = total damage * 1.33 from ALL combat
- Only exception: Recoil damage does not grant Hitpoints XP
- Poison damage does not grant Hitpoints XP

**ScapeAPI Equivalent:**
```
skills
# Deal 100 total damage via melee
skills
# Hitpoints XP should increase by 133
```

---

### TEST-0911: Antipoison Effect
**Category:** Status Cure
**ScapeAPI Command:** `drink antipoison`
**Location:** After being poisoned
**Requirements:** Antipoison potion, poison status

**Steps:**
1. Get poisoned
2. Drink antipoison
3. Verify poison is cured
4. Record immunity duration

**Expected Tick Data:**
- Regular antipoison: cures poison, 90 seconds (150 ticks) immunity
- Super antipoison: cures poison, 6 minutes (600 ticks) immunity
- Anti-venom: cures venom, converts to poison, then cures poison
- Anti-venom+: cures venom immediately, 3 minutes immunity

**Verification:**
- Poison cured on the drink tick
- Immunity timer starts from the drink tick
- Cannot be re-poisoned during immunity

**ScapeAPI Equivalent:**
```
drink antipoison
# Poison cured
# Immune for 150 ticks
```

---

### TEST-0912: Anglerfish Overheal Amount
**Category:** Overheal
**ScapeAPI Command:** `eat anglerfish`
**Location:** Any area
**Requirements:** Anglerfish, full HP

**Steps:**
1. Be at full HP (99/99)
2. Eat an anglerfish
3. Record HP above max

**Expected Tick Data:**
- Anglerfish overheal: depends on Hitpoints level
- At 75-84 HP: heals 21, overheal to max + up to 21
- At 85-92 HP: heals 22, overheal to max + up to 22
- At 93-99 HP: heals 22, overheal to max + up to 22
- Overheal decays back to max via normal stat restoration (1 per 100 ticks)

**Verification:**
- HP exceeds max after eating anglerfish at full HP
- Overheal amount depends on Hitpoints level bracket
- Overhealed HP decays back to max over time

**ScapeAPI Equivalent:**
```
hp
# 99/99
eat anglerfish
hp
# 121/99 (overhealed)
# Decays back to 99 over time
```

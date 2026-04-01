# Food and Potions Tests

## Overview
Food heals HP with a 3-tick eating delay. Potions provide temporary stat boosts that decay over time. Combo eating allows consuming multiple items per tick. This file tests healing amounts, delay timing, potion boost formulas, and interaction with combat timing.

## Prerequisites
- Various food types (shrimp through anglerfish)
- Various potions (attack, strength, defence, ranging, magic, super variants, divine)
- Saradomin brew, super restore
- Karambwan for combo eating

---

## Tests

### TEST-2501: Food Healing Amounts
**Category:** Healing
**ScapeAPI Command:** `eat`
**Location:** Any area
**Requirements:** Various food

**Steps:**
1. Lower HP by 30+ below max
2. Eat shrimp, record HP change (+3)
3. Eat lobster (+12), swordfish (+14), monkfish (+16), shark (+20), manta ray (+22), anglerfish (+22)

**Expected Tick Data:**
- Shrimp: 3, Trout: 7, Salmon: 9, Tuna: 10, Lobster: 12, Swordfish: 14
- Monkfish: 16, Shark: 20, Manta ray: 22, Dark crab: 22, Anglerfish: 22 (can overheal)
- HP capped at max for all food except anglerfish and brew
- 3-tick eat delay on all food

**Verification:**
- Each food heals exact listed amount
- Cannot exceed max HP (except anglerfish)
- 3-tick delay after eating

**ScapeAPI Equivalent:**
```
eat shrimp
hp
# +3 HP
eat shark
hp
# +20 HP
```

---

### TEST-2502: Eating Delay Effect on Combat
**Category:** Timing
**ScapeAPI Command:** `eat`, `attack`
**Location:** In combat
**Requirements:** Food, weapon

**Steps:**
1. Attack a monster with scimitar (4-tick weapon)
2. Let auto-attack cycle normally
3. Eat food mid-combat
4. Record delay to next attack after eating

**Expected Tick Data:**
- Eating adds 3 ticks to the attack timer
- If attack was due in 2 ticks: eating pushes it to eat_tick + 3
- Cannot attack during the 3-tick eat delay
- Can move during eat delay
- Eating does not interrupt NPC attacks (they still hit you)

**Verification:**
- Attack timer reset to 3 ticks after eat
- Cannot attack during eat delay
- NPC attacks unaffected by player eating

**ScapeAPI Equivalent:**
```
attack cow
eat lobster
# Next attack delayed by 3 ticks
```

---

### TEST-2503: Combo Eating (Food + Karambwan + Brew)
**Category:** Combo Eating
**ScapeAPI Command:** `eat`, `drink`
**Location:** Any area
**Requirements:** Shark, karambwan, saradomin brew

**Steps:**
1. Lower HP significantly
2. Eat shark (+20)
3. Immediately eat karambwan (+18)
4. Immediately drink saradomin brew (+16 at 99 HP)
5. All on the same tick

**Expected Tick Data:**
- Shark + karambwan: both consumed on same tick = +38 HP
- Add brew: +54 HP in one tick
- Only 3-tick total delay (not 9)
- Order matters: food -> karambwan -> brew (within same tick)
- Karambwan is the only food that can combo with regular food

**Verification:**
- Total healing = sum of all three sources
- Single 3-tick delay for the entire combo
- Only karambwan combos (not two regular foods)

**ScapeAPI Equivalent:**
```
eat shark
eat karambwan
drink saradomin brew
hp
# HP increased by ~54
```

---

### TEST-2504: Super Attack Potion Boost Formula
**Category:** Potions
**ScapeAPI Command:** `drink super attack`, `skills`
**Location:** Any area
**Requirements:** Super attack potion, known attack level

**Steps:**
1. Record attack level (e.g., 80)
2. Drink super attack
3. Record boosted attack level
4. Calculate: floor(80 * 0.15) + 5 = 12 + 5 = 17, boosted to 97

**Expected Tick Data:**
- Super attack: floor(level * 0.15) + 5
- At 70: floor(10.5) + 5 = 15, boosted to 85
- At 80: floor(12) + 5 = 17, boosted to 97
- At 99: floor(14.85) + 5 = 19, boosted to 118
- Boost decays 1 level per 60 seconds (100 ticks)
- 3-tick drink delay

**Verification:**
- Boost amount matches formula exactly
- Decay rate: 1 level per 100 ticks

**ScapeAPI Equivalent:**
```
skills
# Attack: 80
drink super attack
skills
# Attack: 97 (boosted +17)
```

---

### TEST-2505: Super Strength Potion Boost Formula
**Category:** Potions
**ScapeAPI Command:** `drink super strength`, `skills`
**Location:** Any area
**Requirements:** Super strength potion, known strength level

**Steps:**
1. Record strength level
2. Drink super strength
3. Verify boost = floor(level * 0.15) + 5
4. Check maxhit increase

**Expected Tick Data:**
- Same formula as super attack: floor(level * 0.15) + 5
- At 99: boost to 118 (+19)
- Max hit significantly increases with strength boost
- Decay: 1 level per 100 ticks

**Verification:**
- Boost matches formula
- Max hit increases correspondingly

**ScapeAPI Equivalent:**
```
drink super strength
maxhit
# Max hit should be higher
skills
# Strength boosted
```

---

### TEST-2506: Ranging Potion Boost
**Category:** Potions
**ScapeAPI Command:** `drink ranging potion`, `skills`
**Location:** Any area
**Requirements:** Ranging potion, known ranged level

**Steps:**
1. Record ranged level (e.g., 90)
2. Drink ranging potion
3. Record boosted level
4. Formula: floor(level * 0.10) + 4

**Expected Tick Data:**
- Ranging potion: floor(level * 0.10) + 4
- At 90: floor(9) + 4 = 13, boosted to 103
- At 99: floor(9.9) + 4 = 13, boosted to 112
- Weaker than super combat equivalent
- 3-tick drink delay, same decay rate

**Verification:**
- Boost matches formula
- Ranged max hit increases

**ScapeAPI Equivalent:**
```
drink ranging potion
skills
# Ranged: 103 (90 + 13)
```

---

### TEST-2507: Divine Potion (No Decay)
**Category:** Potions
**ScapeAPI Command:** `drink divine super combat`
**Location:** Any area
**Requirements:** Divine super combat potion

**Steps:**
1. Drink divine super combat
2. Record boost amount
3. Wait 5 minutes and check stats
4. Verify no decay during the duration

**Expected Tick Data:**
- Divine potions: same boost as super version
- No stat decay for 5 minutes (500 ticks)
- Costs 10% of current HP per dose (recoil damage)
- After 5 minutes: boost instantly drops to base level
- Divine super combat: boosts Attack, Strength, Defence simultaneously

**Verification:**
- No decay during 5-minute window
- 10% HP cost on drink
- After duration: boost gone instantly

**ScapeAPI Equivalent:**
```
hp
drink divine super combat
hp
# HP decreased by 10% (cost)
skills
# All melee stats boosted
# Wait 500 ticks
skills
# Boost maintained for 5 minutes then drops
```

---

### TEST-2508: Saradomin Brew Stat Effects
**Category:** Potions
**ScapeAPI Command:** `drink saradomin brew`, `skills`
**Location:** Any area
**Requirements:** Saradomin brew, combat stats to observe changes

**Steps:**
1. Record all combat stats
2. Drink saradomin brew
3. Record changes to ALL stats

**Expected Tick Data:**
- Heals: floor(HP_level * 0.15) + 2
- Boosts Defence: floor(def_level * 0.20) + 2
- Reduces Attack: floor(atk_level * 0.10) + 2
- Reduces Strength: floor(str_level * 0.10) + 2
- Reduces Magic: floor(mag_level * 0.10) + 2
- Reduces Ranged: floor(rng_level * 0.10) + 2
- Can overheal HP above max

**Verification:**
- All stat changes match formulas
- Defence boosted, all other combat stats reduced
- Overheal possible

**ScapeAPI Equivalent:**
```
drink saradomin brew
skills
# Defence up, Attack/Strength/Magic/Ranged down
hp
# HP may exceed max
```

---

### TEST-2509: Super Restore Counteracting Brew
**Category:** Potions
**ScapeAPI Command:** `drink`, `skills`
**Location:** Any area
**Requirements:** Saradomin brew and super restore

**Steps:**
1. Drink brew (reduces offensive stats)
2. Record reduced stats
3. Drink super restore
4. Verify stats restored to base (or above if potion boost still active)

**Expected Tick Data:**
- Super restore: floor(level * 0.25) + 8 per stat restored
- Restores ALL reduced stats including prayer
- Common pattern: 3 brews then 1 restore
- Restore brings stats back to base level (not above)
- Also restores prayer points

**Verification:**
- Stats restored to at least base level
- Prayer restored by floor(level * 0.25) + 8
- Effective at countering brew reductions

**ScapeAPI Equivalent:**
```
drink saradomin brew
drink saradomin brew
drink saradomin brew
drink super restore
skills
# Stats back at base or near base
```

---

### TEST-2510: Stamina Potion Duration
**Category:** Potions
**ScapeAPI Command:** `drink stamina`, `energy`
**Location:** Open area for running
**Requirements:** Stamina potion

**Steps:**
1. Record run energy
2. Drink stamina potion
3. Run and record drain rate for 200 ticks
4. After 200 ticks: verify stamina expired

**Expected Tick Data:**
- Duration: 200 ticks (2 minutes)
- Effect: reduces run energy drain by 70%
- Drain with stamina = floor(normal_drain * 0.3)
- Stamina icon shows in buff bar
- After 200 ticks: drain returns to normal

**Verification:**
- Drain reduced by exactly 70% during effect
- Effect lasts exactly 200 ticks
- Normal drain resumes after expiry

**ScapeAPI Equivalent:**
```
drink stamina
energy
run
# Drain rate = 30% of normal
# After 200 ticks: normal drain
```

---

### TEST-2511: Antifire Protection Levels
**Category:** Potions
**ScapeAPI Command:** `drink antifire`
**Location:** Dragon area (Blue dragons)
**Requirements:** Antifire potion, anti-dragon shield

**Steps:**
1. Face a dragon with no protection: full dragonfire damage
2. Equip anti-dragon shield only: partial protection
3. Drink antifire only: partial protection
4. Both shield + antifire: full protection
5. Extended super antifire alone: full protection

**Expected Tick Data:**
- No protection: up to 50+ dragonfire damage
- Shield only: reduces to max ~10 damage
- Antifire only: reduces to max ~10 damage
- Shield + antifire: 0 dragonfire damage
- Extended super antifire: 0 dragonfire damage (no shield needed)
- Antifire duration: 6 minutes (600 ticks)
- Extended: 12 minutes (1200 ticks)

**Verification:**
- Protection levels match expected damage reduction
- Duration matches expected ticks
- Stacking rules for shield + potion

**ScapeAPI Equivalent:**
```
drink antifire
equip anti-dragon shield
attack blue dragon
hp
# No dragonfire damage (full protection)
```

---

### TEST-2512: Potion Dose Tracking
**Category:** Doses
**ScapeAPI Command:** `inventory`
**Location:** Any area
**Requirements:** Various potions

**Steps:**
1. Check potion dose (4)
2. Drink 1 dose -> potion (3)
3. Drink another -> potion (2)
4. Continue until empty -> vial

**Expected Tick Data:**
- Potions come in 4 doses: (4), (3), (2), (1)
- Each drink consumes 1 dose
- Item changes ID with each dose: potion(4) -> potion(3) -> potion(2) -> potion(1) -> vial
- Empty vial left in inventory after last dose
- Can drop vials or keep them

**Verification:**
- Dose count decrements by 1 per drink
- Item ID changes per dose level
- Empty vial remains after last dose

**ScapeAPI Equivalent:**
```
inventory
# Super strength(4)
drink super strength
inventory
# Super strength(3)
# Repeat until vial remains
```

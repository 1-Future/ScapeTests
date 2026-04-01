# Combat Special Attack Tests

## Overview
Special attacks are weapon-specific abilities that consume special attack energy (0-100%). Each weapon has a unique special with different energy costs and effects. This file tests special attack activation, energy consumption, energy regeneration, and weapon-specific special effects.

## Prerequisites
- Various special attack weapons: dragon dagger, dragon claws, armadyl godsword, granite maul, dragon warhammer
- 60+ Attack for dragon weapons, 75 for godsword
- Special attack energy at 100%

---

## Tests

### TEST-0701: Special Attack Energy Consumption
**Category:** Energy System
**ScapeAPI Command:** `combat` (spec energy)
**Location:** Any combat area
**Requirements:** Dragon dagger (p++)

**Steps:**
1. Verify special attack energy is at 100%
2. Use dragon dagger special attack (25% cost)
3. Record energy after the special
4. Use it again (25% cost)
5. Record energy

**Expected Tick Data:**
- Starting energy: 100%
- After first spec: 75%
- After second spec: 50%
- Dragon dagger spec: two rapid hits at reduced accuracy
- Energy decreases on the attack tick

**Verification:**
- Energy decreases by exactly 25% per dragon dagger spec
- Can use spec 4 times from full energy
- Cannot use spec if energy is below the cost

**ScapeAPI Equivalent:**
```
combat
# Verify 100% spec energy
attack cow
# Use special attack
combat
# Verify 75% spec energy
```

---

### TEST-0702: Dragon Claws Special Attack
**Category:** Weapon Specials
**ScapeAPI Command:** `attack` (special)
**Location:** Any combat area
**Requirements:** Dragon claws, 60 Attack

**Steps:**
1. Equip dragon claws
2. Use special attack (50% energy)
3. Record all four hitsplats

**Expected Tick Data:**
- Dragon claws spec: 4 rapid hits in a single tick
- Energy cost: 50%
- Hit pattern: if first hit (A) lands, subsequent hits are A/2, A/4, A/4
- If first misses, second hits (B): B/2, B/2
- If first two miss, third hits (C): C/2
- If all miss except fourth: random roll
- All 4 hitsplats appear on the same tick

**Verification:**
- All 4 hits appear simultaneously
- Hit distribution follows the specific pattern
- Total damage can be very high (4x hits)
- 50% energy consumed

**ScapeAPI Equivalent:**
```
equip dragon claws
combat
# Use special attack
# 4 hitsplats should appear
```

---

### TEST-0703: Armadyl Godsword Special Attack
**Category:** Weapon Specials
**ScapeAPI Command:** `attack` (special)
**Location:** Any combat area
**Requirements:** Armadyl godsword, 75 Attack

**Steps:**
1. Equip Armadyl godsword
2. Use special attack (50% energy)
3. Record the damage

**Expected Tick Data:**
- AGS spec: 37.5% increased accuracy, damage multiplied by 1.375
- Energy cost: 50%
- Single massive hit
- Max hit with spec = floor(normal_max_hit * 1.375) + 1 (the +1 from rounding)
- Special animation: overhead slash

**Verification:**
- Damage is higher than normal max hit
- Increased accuracy makes splashing rarer
- 50% energy consumed

**ScapeAPI Equivalent:**
```
equip armadyl godsword
maxhit
# Use special attack
# Damage should be up to 1.375x normal max hit
```

---

### TEST-0704: Dragon Warhammer Special Attack
**Category:** Weapon Specials
**ScapeAPI Command:** `attack` (special)
**Location:** Any boss or high-defence monster
**Requirements:** Dragon warhammer, 60 Attack

**Steps:**
1. Equip dragon warhammer
2. Use special attack (50% energy)
3. Record whether the hit lands
4. If hit lands, check target's defence reduction

**Expected Tick Data:**
- DWH spec: on hit, reduces target defence by 30%
- Energy cost: 50%
- If the hit is a 0 (miss), no defence reduction applied
- If hit lands (even 0 damage hit), defence reduces
- New defence = floor(old_defence * 0.7)
- Stacks: second DWH spec reduces to floor(reduced * 0.7) again

**Verification:**
- Defence reduction is exactly 30% of current defence (not base)
- Stacking DWH specs compound: 70% then 70% of 70% = 49% total
- Only applies on successful hit (not splash/miss)

**ScapeAPI Equivalent:**
```
equip dragon warhammer
# Use special attack
# Target defence reduced by 30% if hit lands
```

---

### TEST-0705: Granite Maul Special Attack (Instant)
**Category:** Weapon Specials
**ScapeAPI Command:** `attack` (special)
**Location:** Any combat area
**Requirements:** Granite maul, 50 Attack and Strength

**Steps:**
1. Equip granite maul
2. Use special attack immediately after a normal attack
3. Record whether both hits appear on the same tick

**Expected Tick Data:**
- Granite maul spec: instant attack (no tick delay)
- Energy cost: 50%
- Can be used immediately after ANY attack (including another weapon's attack)
- The spec hit appears on the same tick as the trigger
- Common PvP combo: AGS spec -> granite maul spec on same tick

**Verification:**
- Spec attack fires instantly (0 tick delay)
- Can stack with another weapon's attack on the same tick
- This is the core of "spec stacking" in PvP

**ScapeAPI Equivalent:**
```
equip granite maul
attack cow
# Use special immediately
# Spec hit should appear same tick or next tick
```

---

### TEST-0706: Special Attack Energy Regeneration
**Category:** Energy Regen
**ScapeAPI Command:** `combat`
**Location:** Any area (standing still)
**Requirements:** Spec energy below 100%

**Steps:**
1. Use special attacks to drain energy to 0%
2. Stand still and record energy every 50 ticks
3. Time until 100% is reached

**Expected Tick Data:**
- Regen rate: 10% every 50 ticks (30 seconds)
- From 0% to 100%: 500 ticks (5 minutes)
- Energy increases in discrete 10% jumps
- Regen occurs regardless of activity (combat, skilling, standing)

**Verification:**
- Exactly 10% per 50 ticks
- 500 ticks from 0% to 100%
- Regen rate is constant (not affected by anything in base OSRS)

**ScapeAPI Equivalent:**
```
combat
# Spec energy at 0%
# Wait 50 ticks
combat
# Spec energy should be 10%
```

---

### TEST-0707: Spec Transfer with Energy Transfer Spell
**Category:** Energy Transfer
**ScapeAPI Command:** N/A (Lunar spellbook)
**Location:** Anywhere with a partner
**Requirements:** Lunar spellbook, Energy Transfer spell, 91 Magic

**Steps:**
1. Have a partner with depleted spec energy
2. Cast Energy Transfer on the partner
3. Record your spec energy lost and their spec energy gained

**Expected Tick Data:**
- Energy Transfer: transfers your spec energy to the target
- Costs: 3 astral, 2 nature, 1 law rune
- Transfers 100% of YOUR remaining spec energy to them
- Also costs 10% of your HP
- Target gains the transferred spec energy

**Verification:**
- Your spec energy drops to 0%
- Target gains whatever you transferred
- HP cost is 10% of current HP

**ScapeAPI Equivalent:**
```
# Lunar spellbook required
# Cast energy transfer on partner
# Your spec goes to 0, partner gains it
```

---

### TEST-0708: Vengeance Spell Timing
**Category:** PvP Specials
**ScapeAPI Command:** N/A (Lunar spell)
**Location:** PvP scenario
**Requirements:** Lunar spellbook, 94 Magic, Vengeance runes

**Steps:**
1. Cast Vengeance (buff on self)
2. Wait for an incoming hit
3. Record the reflected damage

**Expected Tick Data:**
- Vengeance: reflects 75% of the next incoming hit back to attacker
- 30-second cooldown between casts
- "Taste vengeance!" message appears on proc
- Reflect damage = floor(incoming_damage * 0.75)
- Only works on the first hit after casting (consumed)

**Verification:**
- Exactly 75% of incoming damage reflected
- Single use per cast
- 50-tick cooldown (30 seconds)

**ScapeAPI Equivalent:**
```
# Cast vengeance
# Take a hit of 30
# Attacker takes floor(30 * 0.75) = 22 reflected damage
```

---

### TEST-0709: Dragon Dagger Special (Double Hit)
**Category:** Weapon Specials
**ScapeAPI Command:** `attack` (special)
**Location:** Any combat area
**Requirements:** Dragon dagger (p++), 60 Attack

**Steps:**
1. Equip dragon dagger (p++)
2. Use special attack
3. Record both hitsplats

**Expected Tick Data:**
- Two rapid hits on a single tick
- Energy cost: 25%
- Each hit has independent accuracy and damage roll
- Both hits can be 0s (misses)
- Each hit can proc poison independently (p++ version)
- Raised accuracy for the special attack

**Verification:**
- Two hitsplats appear on the same tick
- Each hit rolls 0 to max hit independently
- Poison can proc from either hit
- 25% energy cost allows 4 specs from full

**ScapeAPI Equivalent:**
```
equip dragon dagger
# Use special attack
# Two hits should appear
```

---

### TEST-0710: Saradomin Godsword Special (Healing)
**Category:** Weapon Specials
**ScapeAPI Command:** `attack` (special)
**Location:** Any PvM area
**Requirements:** Saradomin godsword, 75 Attack

**Steps:**
1. Lower HP and prayer points
2. Equip SGS
3. Use special attack
4. Record HP and prayer restoration

**Expected Tick Data:**
- SGS spec: 50% accuracy boost, damage * 0.5 restored as HP, damage * 0.25 restored as prayer
- Energy cost: 50%
- Minimum heal: 10 HP, minimum prayer restore: 5
- A hit of 40 heals 20 HP and restores 10 prayer
- Special animation: pink/white glow

**Verification:**
- HP restored = max(floor(damage * 0.5), 10)
- Prayer restored = max(floor(damage * 0.25), 5)
- Minimum values apply even on low hits

**ScapeAPI Equivalent:**
```
equip saradomin godsword
hp
# Use special attack
hp
# HP should increase by max(floor(damage/2), 10)
```

---

### TEST-0711: Toxic Blowpipe Special (Healing)
**Category:** Weapon Specials
**ScapeAPI Command:** `attack` (special)
**Location:** Any PvM area
**Requirements:** Toxic blowpipe (charged), 75 Ranged

**Steps:**
1. Lower HP below max
2. Use toxic blowpipe special attack
3. Record healing amount

**Expected Tick Data:**
- Blowpipe spec: 50% accuracy boost, heals player for 50% of damage dealt
- Energy cost: 50%
- Attack speed same as normal (2 ticks on rapid)
- Heal = floor(damage * 0.5)
- Also has chance to apply venom

**Verification:**
- Heal amount equals half the damage dealt
- 50% energy consumed
- Venom can proc from the special

**ScapeAPI Equivalent:**
```
equip toxic blowpipe
hp
# Use special attack
hp
# HP should increase by floor(damage / 2)
```

---

### TEST-0712: Bandos Godsword Special (Defence Drain)
**Category:** Weapon Specials
**ScapeAPI Command:** `attack` (special)
**Location:** Any boss
**Requirements:** Bandos godsword, 75 Attack

**Steps:**
1. Equip BGS
2. Use special attack
3. Record damage dealt and target defence change

**Expected Tick Data:**
- BGS spec: 21% accuracy boost, drains target defence equal to damage dealt
- Energy cost: 50%
- Defence drain = damage dealt
- A hit of 50 drains 50 defence levels from the target
- Stacks: defence can be drained to 0
- If damage exceeds remaining defence, excess drains other stats in order: strength, attack, magic, ranged

**Verification:**
- Defence drain equals the damage dealt exactly
- Cannot drain below 0
- Excess rolls over to other stats

**ScapeAPI Equivalent:**
```
equip bandos godsword
# Use special attack
# Target defence reduced by the damage dealt
```

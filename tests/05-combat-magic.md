# Combat Magic Tests

## Overview
Magic combat uses runes as ammunition, can attack from distance, and has unique effects like freezing, teleblocking, and stat reduction. Spells have fixed max hits that scale with magic level and equipment. This file tests spell casting, rune consumption, splash mechanics, and spellbook-specific features.

## Prerequisites
- 70+ Magic recommended
- Standard, Ancient, and Lunar spellbooks accessible
- Rune supply: air, water, earth, fire, death, blood, soul, law runes
- Magic equipment: staff (autocast), mystic robes
- Elemental staves for rune saving

---

## Tests

### TEST-0501: Standard Spell Casting (Fire Strike)
**Category:** Basic Spellcasting
**ScapeAPI Command:** `spells`, `attack`
**Location:** Lumbridge cows
**Requirements:** 13 Magic, air runes, mind runes

**Steps:**
1. Equip a staff and set autocast to Fire Strike
2. Attack a cow
3. Record rune consumption, damage, and XP per cast

**Expected Tick Data:**
- Fire Strike: max hit 8, requires 2 air runes + 1 mind rune per cast
- Attack speed: 5 ticks (3.0 seconds)
- Runes consumed on the cast tick
- On hit: damage 0-8, Magic XP = damage * 2 + base XP (11.5 for Fire Strike)
- On miss (splash): 0 damage, blue hitsplat, still uses runes, base XP only

**Verification:**
- Correct rune consumption per cast
- Max hit of 8
- XP formula: base_xp + (damage * 2) for combat spells

**ScapeAPI Equivalent:**
```
spells
# Select Fire Strike
attack cow
inventory
# Verify runes consumed
skills
# Verify Magic XP gained
```

---

### TEST-0502: Splash Rate (Magic Accuracy)
**Category:** Accuracy
**ScapeAPI Command:** `attack` with low magic bonus
**Location:** Lumbridge cows
**Requirements:** Full melee armor (negative magic attack bonus), any combat spell

**Steps:**
1. Equip full plate armor (heavy negative magic bonus)
2. Cast combat spells at a target
3. Record hits vs splashes over 100 casts

**Expected Tick Data:**
- With strong negative magic bonus, nearly every spell splashes
- Splash = blue hitsplat with 0 damage
- Splash animation: blue circle around target
- Runes still consumed on splash
- Base magic XP still granted on splash (no damage XP component)

**Verification:**
- Splash rate approaches 100% with very negative magic bonus
- Magic accuracy uses: effective_magic * (magic_attack_bonus + 64)
- Negative equipment bonus drastically reduces accuracy

**ScapeAPI Equivalent:**
```
equip rune platebody
equip rune platelegs
equip rune full helm
attack cow
# Should splash frequently
```

---

### TEST-0503: Ancient Magicks (Ice Barrage)
**Category:** Ancient Spellbook
**ScapeAPI Command:** `spells`, `attack`
**Location:** Multi-combat area
**Requirements:** 94 Magic, Desert Treasure completed, blood and death runes

**Steps:**
1. Switch to Ancient spellbook
2. Set autocast to Ice Barrage
3. Attack a target in a multi-combat area
4. Record freeze effect, AoE damage, and rune consumption

**Expected Tick Data:**
- Ice Barrage: max hit 30, freezes for 20 seconds (33 ticks)
- Rune cost: 2 blood runes + 4 death runes + 6 water runes per cast
- AoE: hits all targets in a 3x3 area around the primary target
- Frozen targets cannot move but can still attack
- Attack speed: 5 ticks

**Verification:**
- Freeze duration is exactly 33 ticks
- AoE hits multiple targets
- Each target gets independent accuracy and damage roll
- Correct rune consumption

**ScapeAPI Equivalent:**
```
spells
# Select Ice Barrage
attack monster
# Target should be frozen
# Nearby monsters should also take damage
```

---

### TEST-0504: Elemental Staff Rune Saving
**Category:** Rune Economy
**ScapeAPI Command:** `inventory`
**Location:** Any combat area
**Requirements:** Staff of fire (provides unlimited fire runes), combat spell requiring fire runes

**Steps:**
1. Equip Staff of Fire
2. Cast Fire Bolt (requires 3 fire runes + 1 death rune + 4 air runes)
3. Check if fire runes are consumed

**Expected Tick Data:**
- Staff of Fire provides unlimited fire runes
- Only death runes and air runes consumed per cast
- Fire rune requirement satisfied by the staff
- No fire runes removed from inventory

**Verification:**
- Elemental staves eliminate the rune cost for their element
- Other required runes still consumed normally
- Mystic staves provide the same benefit as basic elemental staves

**ScapeAPI Equivalent:**
```
equip staff of fire
inventory
# Cast fire bolt
attack cow
inventory
# Fire runes unchanged, death and air runes consumed
```

---

### TEST-0505: Autocasting vs Manual Casting
**Category:** Cast Mechanics
**ScapeAPI Command:** `spells`, `attack`
**Location:** Any combat area
**Requirements:** Staff with autocast, runes

**Steps:**
1. Set autocast to Fire Blast
2. Attack a target -- observe continuous casting
3. Remove autocast
4. Manually select Fire Blast from spellbook and click target
5. Observe single cast behavior

**Expected Tick Data:**
- Autocast: spell fires automatically every weapon speed ticks (5 ticks for powered staves)
- Manual cast: single spell fires, then player stops attacking
- Manual cast may have a 1-tick faster first cast than autocast
- Both consume the same runes per cast

**Verification:**
- Autocast continues attacking until target dies or player moves
- Manual cast fires once per click
- Same accuracy and damage for both methods

**ScapeAPI Equivalent:**
```
spells fire blast
attack cow
# Autocast mode: continuous
# Manual mode: single cast
```

---

### TEST-0506: Magic Max Hit with Equipment Bonus
**Category:** Damage Formula
**ScapeAPI Command:** `maxhit`
**Location:** Any area
**Requirements:** Magic equipment with magic damage bonus

**Steps:**
1. Record base max hit of Fire Blast (16)
2. Equip occult necklace (+10% magic damage)
3. Calculate new max hit: floor(16 * 1.10) = 17
4. Attack 200+ times and record highest damage

**Expected Tick Data:**
- Base Fire Blast max hit: 16
- With occult necklace: 17
- Magic damage bonus is multiplicative
- Multiple damage bonuses stack multiplicatively

**Verification:**
- Max hit increases with magic damage bonus equipment
- Formula: floor(base_max * (1 + total_magic_damage_bonus))
- Observed max hit matches calculation

**ScapeAPI Equivalent:**
```
equip occult necklace
maxhit
# Should show increased max hit
```

---

### TEST-0507: Trident/Powered Staff Mechanics
**Category:** Powered Staves
**ScapeAPI Command:** `attack` with trident
**Location:** Any combat area
**Requirements:** Trident of the seas (75+ Magic), charges loaded

**Steps:**
1. Equip charged trident of the seas
2. Attack a target
3. Record damage, charge consumption, and XP

**Expected Tick Data:**
- Trident attack speed: 4 ticks (faster than normal spells at 5 ticks)
- Max hit: floor(magic_level / 3 - 5)
- At 75 magic: max hit = floor(75/3 - 5) = 20
- One charge consumed per attack (1 death rune, 1 fire rune, 5 coins, 1 chaos rune per charge)
- No runes consumed from inventory at attack time (pre-charged)

**Verification:**
- 4-tick attack speed (not 5)
- Max hit scales with magic level
- Charges decrement, not runes from inventory

**ScapeAPI Equivalent:**
```
equip trident of the seas
attack monster
combat
# Verify 4-tick speed
maxhit
# Verify max hit formula
```

---

### TEST-0508: Freeze Spell Duration and Immunity
**Category:** Crowd Control
**ScapeAPI Command:** `attack` with ice spell
**Location:** Any area with monsters
**Requirements:** Ancient spellbook, ice spell runes

**Steps:**
1. Cast Ice Burst on a monster (freeze duration: 10 seconds / 16.67 ticks, rounded to 16)
2. Record tick of freeze and tick of unfreeze
3. Immediately recast ice spell after unfreeze
4. Record whether freeze applies or if immunity window blocks it

**Expected Tick Data:**
- Ice Burst freeze: 16 ticks
- After freeze ends: immunity window of ~3 ticks
- During immunity, ice spells still deal damage but do not freeze
- Monster cannot move during freeze but can attack if in range

**Verification:**
- Freeze duration is exact tick count
- Immunity window prevents chain-freezing
- Damage still applies during immunity even though freeze does not

**ScapeAPI Equivalent:**
```
# Cast ice burst
attack monster
# Monster frozen for 16 ticks
# After unfreeze, 3 tick immunity
# Recast: damage hits but no freeze
```

---

### TEST-0509: High Alchemy Spell
**Category:** Non-Combat Spells
**ScapeAPI Command:** `alch`
**Location:** Any area
**Requirements:** 55 Magic, nature runes, fire runes (or fire staff), item to alch

**Steps:**
1. Note item's high alch value (e.g., rune platebody = 38,400 gp)
2. Cast High Alchemy on the item
3. Record coins received, runes consumed, XP gained

**Expected Tick Data:**
- Alch animation: 5 ticks (3 seconds)
- Item removed from inventory on cast tick
- Coins appear in inventory on cast tick
- Rune cost: 1 nature rune + 5 fire runes (or fire staff)
- XP gained: 65 Magic XP per cast
- High alch value = 60% of item's GE guide price (or store price * 0.6)

**Verification:**
- Correct coin amount received
- Correct runes consumed
- 65 XP per cast regardless of item value
- 5-tick cooldown between casts

**ScapeAPI Equivalent:**
```
alch rune platebody
inventory
# Verify coins received: 38400
# Verify nature rune consumed
skills
# Verify 65 Magic XP gained
```

---

### TEST-0510: Magic Prayer (Mystic Might)
**Category:** Prayer Interaction
**ScapeAPI Command:** `pray mystic might`
**Location:** Any combat area
**Requirements:** 45 Prayer, Ancient/Standard spellbook

**Steps:**
1. Record magic level and max hit without prayer
2. Activate Mystic Might (+15% magic accuracy and damage)
3. Record new max hit and accuracy

**Expected Tick Data:**
- Mystic Might: 15% magic accuracy boost, 0% damage boost (OSRS Mystic Might only boosts accuracy)
- Prayer drain rate: 1 point per ~6 seconds
- Effective magic level increased by 15% for accuracy roll

**Verification:**
- Accuracy improves with Mystic Might
- Prayer drain rate matches expected rate
- Augury (if available): +25% magic accuracy, +25% magic defence

**ScapeAPI Equivalent:**
```
pray mystic might
maxhit
# Check accuracy improvement
skills
# Prayer points draining
```

---

### TEST-0511: Vulnerability Spell
**Category:** Debuff Spells
**ScapeAPI Command:** `spells`
**Location:** Any monster
**Requirements:** 66 Magic, runes for Vulnerability

**Steps:**
1. Cast Vulnerability on a target
2. Record the debuff application
3. Attack the target and record increased damage taken

**Expected Tick Data:**
- Vulnerability reduces target defence by 10% for ~60 seconds
- Splash: no effect applied, runes still consumed
- On success: target takes 10% more damage from all sources
- Runes consumed: 5 earth, 5 water, 1 soul rune

**Verification:**
- Defence reduction of exactly 10%
- Duration matches expected ticks
- Effect stacks with other debuffs or not (check specific interaction)

**ScapeAPI Equivalent:**
```
# Cast vulnerability
attack monster
# Damage should be higher against debuffed target
```

---

### TEST-0512: Charge Spell (God Spells)
**Category:** God Spells
**ScapeAPI Command:** `spells`
**Location:** Mage Arena (wilderness)
**Requirements:** 80 Magic, god cape, god staff, Charge spell

**Steps:**
1. Cast Charge spell (boosts god spell max hit)
2. Record max hit of Claws of Guthix before Charge
3. Record max hit of Claws of Guthix after Charge
4. Time the Charge duration

**Expected Tick Data:**
- Normal god spell max hit: 20
- With Charge: max hit 30
- Charge duration: 7 minutes (700 ticks)
- Charge costs: 3 blood runes, 3 fire runes, 3 air runes
- 0 XP granted for casting Charge itself

**Verification:**
- Max hit increases from 20 to 30 with Charge
- Duration is exactly 700 ticks
- Effect expires and max hit returns to 20

**ScapeAPI Equivalent:**
```
# Cast Charge
maxhit
# Should show 30 for god spells
# After 700 ticks, maxhit returns to 20
```

# Animation Tests

## Overview
Every action in OSRS has an associated animation ID. Animations determine visual feedback for combat, skilling, movement, and interactions. This file tests animation IDs, timing, graphic effects (GFX/SpotAnims), and synchronization with game ticks.

## Prerequisites
- Various weapons for combat animations
- Skilling tools for gathering/processing animations
- ScapeTickTracker recording animation IDs

---

## Tests

### TEST-4201: Melee Attack Animation by Weapon Type
**Category:** Combat Animations
**ScapeAPI Command:** `attack`
**Location:** Any combat area
**Requirements:** Various melee weapons
**Steps:**
1. Attack with a scimitar, record animation ID
2. Attack with a longsword, record animation ID
3. Attack with a warhammer, record animation ID
4. Compare animation IDs
**Expected Tick Data:**
- Each weapon type has a unique attack animation
- Scimitar slash: animation ID ~390
- Longsword slash: different ID
- Warhammer crush: different ID
- Animation plays on the attack tick
- Duration is visual only (does not affect tick timing)
**Verification:**
- Unique animation per weapon type
- Animation plays on attack tick
- ScapeAPI-AI must map correct animations
**ScapeAPI Equivalent:**
```
equip rune scimitar
attack cow
# Animation ID recorded
equip rune longsword
attack cow
# Different animation ID
```

### TEST-4202: Ranged Attack Animation and Projectile
**Category:** Combat Animations
**ScapeAPI Command:** `attack`
**Location:** Any combat area
**Requirements:** Ranged weapons
**Steps:**
1. Attack with shortbow
2. Record player animation and projectile animation
3. Attack with crossbow
4. Compare
**Expected Tick Data:**
- Shortbow: draw and fire animation + arrow projectile GFX
- Crossbow: different fire animation + bolt projectile GFX
- Projectile travels from player to target over ticks
- Projectile speed: ~1 tile per tick (visual)
- Damage applies after projectile "arrives"
**Verification:**
- Distinct animation per ranged weapon
- Projectile GFX visible
- Travel time matches distance
**ScapeAPI Equivalent:**
```
equip maple shortbow
attack cow
# Bow animation + arrow projectile
```

### TEST-4203: Magic Spell Animation and GFX
**Category:** Combat Animations
**ScapeAPI Command:** `attack`
**Location:** Any combat area
**Requirements:** Magic spell runes
**Steps:**
1. Cast Fire Strike
2. Record player animation (staff wave) and projectile GFX
3. Record impact GFX on target
4. Cast Ice Barrage and record different GFX
**Expected Tick Data:**
- Player animation: staff wave/cast
- Projectile: fire ball traveling to target
- Impact GFX: fire explosion on target
- Splash GFX: blue circle (on miss)
- Each spell has unique projectile and impact GFX
**Verification:**
- Unique GFX per spell
- Splash visual on miss
- Impact visual on hit
**ScapeAPI Equivalent:**
```
# Cast fire strike
# Player animation: cast
# Projectile: fireball
# Impact: fire explosion or splash
```

### TEST-4204: Skilling Animation Duration
**Category:** Skilling Animations
**ScapeAPI Command:** `mine`, `chop`, `fish`
**Location:** Various skilling spots
**Requirements:** Tools
**Steps:**
1. Mine a rock, record mining animation ID and duration
2. Chop a tree, record woodcutting animation
3. Fish at a spot, record fishing animation
**Expected Tick Data:**
- Mining: pickaxe swing animation, loops every 3-5 ticks
- Woodcutting: axe chop animation, loops every 3-4 ticks
- Fishing: rod/net animation, plays continuously while fishing
- Animation loops until action completes or is interrupted
**Verification:**
- Correct animation per skill and tool
- Animation loops at correct interval
**ScapeAPI Equivalent:**
```
mine iron ore
# Mining animation plays and loops
chop tree
# Chopping animation plays and loops
```

### TEST-4205: Death Animation
**Category:** Death
**ScapeAPI Command:** `hp`
**Location:** Dangerous area
**Requirements:** Low HP, monster nearby
**Steps:**
1. Die to a monster
2. Record death animation ID
3. Record animation duration
**Expected Tick Data:**
- Player death animation: specific ID (~836)
- Duration: ~5 ticks
- Player collapses to the ground
- Items appear on ground after death animation
- Screen transitions to respawn
**Verification:**
- Correct death animation ID
- Duration matches expected ticks
**ScapeAPI Equivalent:**
```
# Death animation plays
# ~5 ticks duration
# Respawn follows
```

### TEST-4206: NPC Death Animation
**Category:** NPC Death
**ScapeAPI Command:** `attack`
**Location:** Any combat area
**Requirements:** Ability to kill NPC
**Steps:**
1. Kill an NPC
2. Record NPC death animation ID and duration
3. Record tick of loot spawn relative to death animation
**Expected Tick Data:**
- Each NPC type has a unique death animation
- Duration varies (2-5 ticks typically)
- Loot spawns at the end of death animation
- NPC disappears after death animation
- Respawn timer starts from death tick (not end of animation)
**Verification:**
- Correct death animation per NPC
- Loot spawn timing correct
**ScapeAPI Equivalent:**
```
attack cow
# Kill cow
# Death animation plays
# Loot spawns after animation
```

### TEST-4207: Teleport Animation
**Category:** Teleport
**ScapeAPI Command:** `teleport`
**Location:** Any area
**Requirements:** Teleport runes
**Steps:**
1. Cast a standard teleport (Varrock)
2. Record teleport animation ID and duration
3. Record GFX (graphic effect at departure point)
**Expected Tick Data:**
- Standard teleport: rising column animation + light GFX
- Ancient teleport: different animation (purple)
- Lunar teleport: different animation (blue)
- Home teleport: long multi-stage animation
- Animation plays for the full cast duration (5 ticks standard)
**Verification:**
- Unique animation per spellbook
- Duration matches cast time
**ScapeAPI Equivalent:**
```
teleport varrock
# Teleport animation: 5 ticks
# Different animation per spellbook type
```

### TEST-4208: Emote Animation IDs
**Category:** Emote Animations
**ScapeAPI Command:** `emote`
**Location:** Any area
**Requirements:** None
**Steps:**
1. Perform "Wave" emote, record animation ID
2. Perform "Dance" emote, record animation ID
3. Perform "Bow" emote, record animation ID
**Expected Tick Data:**
- Each emote has a unique animation ID
- Wave: ~ID 863, Dance: ~ID 866, Bow: ~ID 858
- Duration varies per emote (2-8 ticks)
- Animation plays from start to end unless cancelled
**Verification:**
- Unique ID per emote
- Duration matches expected ticks
**ScapeAPI Equivalent:**
```
emote wave
# Animation ID recorded
# Duration: ~4 ticks
```

### TEST-4209: Equipment Appearance Animation
**Category:** Equipment
**ScapeAPI Command:** `equip`
**Location:** Any area
**Requirements:** Equipment items
**Steps:**
1. Equip a weapon, observe character model change
2. Switch weapon, observe instant model update
3. Record whether equipping has an animation
**Expected Tick Data:**
- Equipping: instant model change (1 tick)
- No equip animation in OSRS (instant swap)
- Character model updates immediately
- Idle stance may change based on weapon type
**Verification:**
- Instant model change
- No animation delay for equipping
**ScapeAPI Equivalent:**
```
equip rune scimitar
# Instant model change
# No equip animation
```

### TEST-4210: Graphic Effect (SpotAnim) Timing
**Category:** GFX
**ScapeAPI Command:** N/A
**Location:** Various
**Requirements:** Access to GFX-triggering content
**Steps:**
1. Observe a prayer activation GFX (overhead icon appears)
2. Observe a protection prayer blocked hit GFX
3. Observe a level up fireworks GFX
**Expected Tick Data:**
- Prayer activation: overhead icon appears on activation tick
- Protected hit: blue hitsplat + prayer protection visual
- Level up: fireworks GFX above player head
- Potion boost: no visual GFX (stat change only)
- Each GFX has an ID, height, and duration
**Verification:**
- Correct GFX for each event
- GFX plays on the correct tick
- Duration matches expected value
**ScapeAPI Equivalent:**
```
# Prayer activation: overhead icon GFX
pray protect from melee
# Icon appears immediately
# Level up: fireworks GFX
```

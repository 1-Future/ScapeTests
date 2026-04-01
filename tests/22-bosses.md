# Boss Tests

## Overview
Bosses are high-level monsters with unique mechanics, phases, special attacks, and valuable drop tables. This file tests boss encounter mechanics, phase transitions, instancing, kill count tracking, and unique loot systems.

## Prerequisites
- High combat stats (85+ recommended)
- BIS gear for the boss being tested
- Food, potions, prayer potions
- Access requirements (quests, Slayer levels, KC)

---

## Tests

### TEST-2201: Boss Instance Creation
**Category:** Instancing
**ScapeAPI Command:** `boss`
**Location:** Any instanced boss (Vorkath, Zulrah)
**Requirements:** Quest/access requirements for the boss

**Steps:**
1. Enter a boss instance (e.g., Vorkath after Dragon Slayer II)
2. Record the entry tick and instance creation
3. Verify you are alone in the instance
4. Leave and re-enter to get a new instance

**Expected Tick Data:**
- Instance creation: 1-2 ticks
- Player teleported into instance on entry
- Instance is private (only you unless group boss)
- Instance fee may apply (e.g., 100k gp for some)
- Items stay in instance for ~15 minutes after death

**Verification:**
- Instance is private
- Entry fee deducted if applicable
- Death mechanics specific to the boss

**ScapeAPI Equivalent:**
```
boss vorkath
# Instance created
# Player teleported inside
```

---

### TEST-2202: Kill Count Tracking
**Category:** KC
**ScapeAPI Command:** `kc`
**Location:** Any boss
**Requirements:** Boss kills

**Steps:**
1. Kill a boss
2. Check kill count (Adventure Log or chat message)
3. Kill again and verify KC increments

**Expected Tick Data:**
- KC increments by 1 on boss death tick
- Chat message: "Your Vorkath kill count is: X"
- KC tracked per boss, per account
- KC used for drop rate calculations in some bosses
- KC viewable in collection log and hiscores

**Verification:**
- KC increments exactly by 1 per kill
- KC persists across sessions
- KC matches between chat and collection log

**ScapeAPI Equivalent:**
```
attack vorkath
# Kill vorkath
kc vorkath
# Output: "Vorkath KC: X"
```

---

### TEST-2203: Boss Phase Transition
**Category:** Phases
**ScapeAPI Command:** `attack`
**Location:** Vorkath
**Requirements:** Dragon Slayer II complete, high combat stats

**Steps:**
1. Attack Vorkath
2. At 50% HP, observe phase change
3. Record new attack pattern
4. Record phase transition tick

**Expected Tick Data:**
- Vorkath has multiple attack patterns that cycle
- Phase changes may occur at HP thresholds
- Boss becomes temporarily invulnerable during transition
- New mechanics activate in each phase
- Transition animation plays

**Verification:**
- Phase transition at correct HP threshold
- New attack pattern activates
- Invulnerability period during transition

**ScapeAPI Equivalent:**
```
attack vorkath
# Phase changes at HP thresholds
# New mechanics in each phase
```

---

### TEST-2204: Unique Drop Rate Verification
**Category:** Drops
**ScapeAPI Command:** `kc`, `attack`
**Location:** Various bosses
**Requirements:** Many boss kills

**Steps:**
1. Kill a boss 500+ times
2. Record all unique drops
3. Calculate observed drop rate
4. Compare with known drop rate

**Expected Tick Data:**
- Vorkath unique (skeletal visage): 1/5000
- Zulrah unique (tanzanite fang): 1/512
- General Graardor (bandos hilt): 1/508
- Drop rates are per kill, independent rolls
- Collection log updates on unique drops

**Verification:**
- Observed drop rate within statistical margin of known rate
- Collection log correctly records uniques
- Each kill is an independent roll

**ScapeAPI Equivalent:**
```
kc vorkath
# After 500 kills, check unique drops
# Compare with 1/5000 rate
```

---

### TEST-2205: Boss Special Attack Mechanics (Vorkath Acid Phase)
**Category:** Boss Mechanics
**ScapeAPI Command:** `attack`
**Location:** Vorkath
**Requirements:** Anti-dragon shield, high combat

**Steps:**
1. During Vorkath fight, observe acid phase
2. Record acid pool placement
3. Walk to avoid acid
4. Record damage if stepping on acid

**Expected Tick Data:**
- Acid pools placed on ground tiles
- Stepping on acid: rapid damage (~8-10 per tick)
- Must walk back and forth during acid phase
- Vorkath fires rapid projectiles during acid (must dodge)
- Phase lasts ~20-30 ticks

**Verification:**
- Acid damage per tick matches expected value
- Acid placement pattern is consistent
- Walking avoids acid damage

**ScapeAPI Equivalent:**
```
attack vorkath
# Acid phase: avoid pools
# Walk during phase to dodge
```

---

### TEST-2206: Boss Respawn Timer (Non-Instanced)
**Category:** Respawning
**ScapeAPI Command:** `boss`
**Location:** Giant Mole (Falador), KBD
**Requirements:** Access to world boss

**Steps:**
1. Kill a world boss
2. Record death tick
3. Wait for respawn
4. Record respawn tick

**Expected Tick Data:**
- Giant Mole: ~100 ticks (60 seconds) respawn
- King Black Dragon: ~100 ticks
- Non-instanced bosses are shared between all players on the world
- First player to tag gets drop priority
- Respawn at fixed spawn location

**Verification:**
- Respawn timer matches expected value
- Boss appears at spawn tile
- Competition with other players on shared bosses

**ScapeAPI Equivalent:**
```
attack giant mole
# Kill
# Wait ~60 seconds
boss
# Giant Mole respawned
```

---

### TEST-2207: Drop Priority (MVP/Most Damage)
**Category:** Loot Rules
**ScapeAPI Command:** `attack`
**Location:** Multi-player boss (GWD)
**Requirements:** Multiple players

**Steps:**
1. Attack a boss with 2+ players
2. Record who dealt the most damage
3. Verify who receives the loot

**Expected Tick Data:**
- Drop priority: player who dealt the most damage
- Loot appears only for that player (instanced loot)
- Some bosses use different rules (e.g., FFA, MVP bonus)
- Ironman accounts have separate loot eligibility rules

**Verification:**
- Most damage dealer receives loot
- Loot is instanced (only visible to recipient initially)
- Damage tracking is per-player

**ScapeAPI Equivalent:**
```
attack boss
# With multiple players
# Most damage = loot rights
```

---

### TEST-2208: Boss Slayer Task
**Category:** Slayer
**ScapeAPI Command:** `task`, `attack`
**Location:** Boss variant of Slayer creature
**Requirements:** Slayer task for the relevant creature, boss access

**Steps:**
1. Get a Slayer task (e.g., Greater Demons)
2. Kill the boss variant (Kril Tsutsaroth)
3. Verify kill counts toward Slayer task
4. Verify Slayer helm bonus applies

**Expected Tick Data:**
- Boss variants count toward Slayer tasks
- Slayer helm (i) bonus applies against boss (16.67% accuracy/damage)
- Both Slayer XP and boss KC credited per kill
- Boss kills count as 1 toward the task total

**Verification:**
- Boss kill decrements Slayer task count
- Slayer helm bonus active during boss fight
- Slayer XP granted per kill

**ScapeAPI Equivalent:**
```
task
# Task: Greater Demons, 150 remaining
attack kril tsutsaroth
task
# Task: Greater Demons, 149 remaining
```

---

### TEST-2209: Death at a Boss (Item Reclaim)
**Category:** Death
**ScapeAPI Command:** `hp`
**Location:** Any boss instance
**Requirements:** Items, boss access

**Steps:**
1. Die at a boss instance
2. Record item behavior
3. Return to the instance to collect items
4. Alternatively, pay death fee at Death's office

**Expected Tick Data:**
- Items remain in the instance for ~15 minutes
- Can return to the instance to collect
- If instance collapses: items go to Death's office
- Death's office: pay fee based on item value to reclaim
- Fee capped at a maximum amount
- Untradeable items: kept on death (may need repair)

**Verification:**
- Items accessible in instance for ~15 minutes
- Death's office holds items if instance expires
- Fee calculation based on item value

**ScapeAPI Equivalent:**
```
# Die at boss
# Return to instance within 15 minutes
# Or visit Death's office and pay fee
```

---

### TEST-2210: Boss Log Entry
**Category:** Collection Log
**ScapeAPI Command:** `boss`, `kc`
**Location:** Collection log interface
**Requirements:** Boss kills with drops received

**Steps:**
1. Open collection log
2. Navigate to the boss section
3. Check recorded unique drops and KC
4. Kill a boss and get a new unique
5. Verify collection log updates

**Expected Tick Data:**
- Collection log updates on the kill tick when unique is received
- Shows all possible uniques per boss
- Obtained items are colored/highlighted
- KC shown alongside drop log
- Chat message for collection log entries

**Verification:**
- Log updates immediately on unique drop
- KC matches actual kills
- All possible uniques listed correctly

**ScapeAPI Equivalent:**
```
kc vorkath
# Shows KC and unique drops obtained
```

---

### TEST-2211: GWD Kill Count Requirement
**Category:** Access
**ScapeAPI Command:** `kc`
**Location:** God Wars Dungeon
**Requirements:** 70+ combat stats, GWD access

**Steps:**
1. Enter GWD main area
2. Kill followers of a god (40 KC required for most bosses)
3. Check KC display
4. At 40 KC, enter the boss room

**Expected Tick Data:**
- Each god's room requires 40 follower kills (KC)
- KC displayed on screen while in GWD
- Must be specific god's followers (e.g., Zamorak followers for K'ril)
- KC resets on leaving GWD
- Ecumenical key bypasses KC requirement

**Verification:**
- Cannot enter boss room below 40 KC
- KC increments per follower killed
- Key bypasses requirement

**ScapeAPI Equivalent:**
```
kc
# GWD follower KC
# At 40: boss room accessible
```

---

### TEST-2212: Boss Pet Insurance
**Category:** Pets
**ScapeAPI Command:** N/A
**Location:** Probita (pet insurance NPC)
**Requirements:** A boss pet

**Steps:**
1. Obtain a boss pet
2. Visit Probita in Varrock
3. Insure the pet for 500,000 gp
4. Die with pet following
5. Reclaim pet from Probita

**Expected Tick Data:**
- Insurance cost: 500,000 gp per pet
- Insured pet: can be reclaimed from Probita for 1,000,000 gp after death
- Uninsured pet: lost forever on death
- Insurance is permanent (pay once)
- Reclaim fee: 1,000,000 gp per reclaim

**Verification:**
- Insurance cost correct
- Pet recoverable after death
- Reclaim fee correct

**ScapeAPI Equivalent:**
```
# Insure pet for 500k
# Die with pet
# Reclaim from Probita for 1M
```

# Minigame Tests

## Overview
Minigames provide alternative gameplay with unique rules, rewards, and safe death mechanics. This file tests core minigame mechanics including point systems, rewards, and game-specific rules.

## Prerequisites
- Various combat and skill levels
- Access to minigame locations
- Group for team-based minigames

---

## Tests

### TEST-3201: Pest Control (Point System)
**Category:** Combat Minigame
**ScapeAPI Command:** N/A
**Location:** Pest Control island
**Requirements:** 40+ combat
**Steps:**
1. Join a Pest Control boat (novice/intermediate/veteran)
2. Play a round: protect the Void Knight, kill portals
3. Record points earned on win/loss
**Expected Tick Data:**
- Win: points based on boat tier (novice 2, intermediate 3, veteran 4)
- Loss: 0 points
- Must deal minimum damage to qualify
- Game lasts until all portals destroyed or Knight dies
- Points spent on Void equipment (250 points per piece)
**Verification:**
- Correct points per tier
- Minimum damage threshold enforced
**ScapeAPI Equivalent:**
```
# Pest Control: combat minigame
# Win: points based on tier
# Buy void equipment with points
```

### TEST-3202: Nightmare Zone (NMZ) Points and Bosses
**Category:** Combat Minigame
**ScapeAPI Command:** N/A
**Location:** Nightmare Zone (north of Yanille)
**Requirements:** Quest bosses defeated previously
**Steps:**
1. Enter NMZ instance (normal or hard mode)
2. Fight quest bosses
3. Record points per kill
4. Buy imbues from reward shop
**Expected Tick Data:**
- Hard mode: more points per kill
- Points used for imbues (ring, helm, etc.)
- Absorption and overload potions available in NMZ
- AFK-able for extended periods
**Verification:**
- Points per boss match expected values
- Imbue costs correct
**ScapeAPI Equivalent:**
```
# NMZ instance
# Fight bosses for points
# Buy imbues
```

### TEST-3203: Barbarian Assault (Role System)
**Category:** Team Minigame
**ScapeAPI Command:** N/A
**Location:** Barbarian Assault (south of lighthouse)
**Requirements:** 5-player team
**Steps:**
1. Form a team of 5 (Attacker, Defender, Collector, Healer, 2nd Attacker)
2. Complete waves 1-10
3. Record points per role
**Expected Tick Data:**
- Each role has unique mechanics
- Points earned per wave per role
- Queen kill on wave 10 for high-level gambles
- Points buy Fighter Torso, other rewards
**Verification:**
- Role mechanics function correctly
- Points match per wave
**ScapeAPI Equivalent:**
```
# Barbarian Assault: team minigame
# Role-based gameplay
# Points for rewards
```

### TEST-3204: Castle Wars (CTF Mechanics)
**Category:** PvP Minigame
**ScapeAPI Command:** N/A
**Location:** Castle Wars (south of Observatory)
**Requirements:** None
**Steps:**
1. Join Saradomin or Zamorak team
2. Play capture-the-flag
3. Record game timer, scoring, and rewards
**Expected Tick Data:**
- 20-minute games
- Score by capturing enemy flag and returning to base
- Safe death (keep all items)
- Tickets earned per game (3 for win, 2 for draw, 1 for loss)
- Tickets buy cosmetic rewards (gold/trimmed decorative armor)
**Verification:**
- 20-minute timer
- Correct ticket rewards
**ScapeAPI Equivalent:**
```
# Castle Wars: PvP capture the flag
# Safe death, tickets earned
```

### TEST-3205: Wintertodt (Skilling Boss)
**Category:** Skilling Minigame
**ScapeAPI Command:** N/A
**Location:** Wintertodt camp (Great Kourend)
**Requirements:** 50 Firemaking
**Steps:**
1. Enter Wintertodt arena
2. Chop roots, fletch kindling, feed brazier
3. Record XP and points per action
**Expected Tick Data:**
- Firemaking XP: scales with level
- Construction, Woodcutting, Fletching XP also gained
- Supply crate reward based on points (500+ for max)
- Boss damage scales inversely with HP and Firemaking level
- Low HP builds take less damage
**Verification:**
- XP scales with Firemaking level
- Damage scales inversely with HP level
- Supply crate contents based on skill levels
**ScapeAPI Equivalent:**
```
# Wintertodt: skilling boss
# Multiple skill XP earned
# Supply crate rewards
```

### TEST-3206: Guardians of the Rift (Runecrafting)
**Category:** Skilling Minigame
**ScapeAPI Command:** N/A
**Location:** Temple of the Eye
**Requirements:** 27 Runecrafting
**Steps:**
1. Enter Guardians of the Rift game
2. Mine essence, craft runes, power the barriers
3. Record XP and reward points
**Expected Tick Data:**
- Runecrafting XP from crafting at altars
- Points for powering the Great Guardian
- Rewards: Raiments of the Eye outfit (+60% rune output)
- Game lasts until boss dies or timer ends
**Verification:**
- XP matches Runecrafting level calculations
- Points earned correctly
**ScapeAPI Equivalent:**
```
# Guardians of the Rift
# Runecrafting minigame
# Points for outfit rewards
```

### TEST-3207: LMS (Last Man Standing)
**Category:** PvP Minigame
**ScapeAPI Command:** N/A
**Location:** Ferox Enclave
**Requirements:** None (pre-set gear provided)
**Steps:**
1. Join LMS game
2. Fight other players with provided gear
3. Last player standing wins
**Expected Tick Data:**
- Pre-set equipment (no risk)
- Battle royale: fight until 1 remains
- Prayer and food provided
- Points earned (win = 3, 2nd = 2, etc.)
- Points buy rewards (MSB scroll, rune pouch note)
**Verification:**
- Safe death (no risk)
- Correct point rewards
**ScapeAPI Equivalent:**
```
# LMS: PvP battle royale
# No risk, points earned
```

### TEST-3208: Tempoross (Fishing Boss)
**Category:** Skilling Minigame
**ScapeAPI Command:** N/A
**Location:** Ruins of Unkah
**Requirements:** 35 Fishing
**Steps:**
1. Board the ship to fight Tempoross
2. Fish harpoonfish, cook them, fire them at the boss
3. Record Fishing XP and reward points
**Expected Tick Data:**
- Fishing XP from catching harpoonfish
- Cooking XP from cooking
- Reward permits for fishing-related loot
- Spirit angler outfit from rewards
**Verification:**
- XP rates match expected values
- Permit rewards correct
**ScapeAPI Equivalent:**
```
# Tempoross: fishing boss
# Fishing + Cooking XP
# Permit rewards
```

### TEST-3209: Volcanic Mine (Mining)
**Category:** Skilling Minigame
**ScapeAPI Command:** N/A
**Location:** Fossil Island
**Requirements:** 50 Mining, Bone Voyage quest
**Steps:**
1. Enter Volcanic Mine
2. Mine volcanic material before eruption
3. Record Mining XP per action
**Expected Tick Data:**
- Highest Mining XP/hr at higher levels
- Points for reward shop
- Team-based (up to 50 players)
- Timer: mine before volcano erupts
**Verification:**
- XP rates match expected values
- Timer mechanics correct
**ScapeAPI Equivalent:**
```
# Volcanic Mine
# High Mining XP
# Timer-based mechanics
```

### TEST-3210: Hallowed Sepulchre (Agility)
**Category:** Skilling Minigame
**ScapeAPI Command:** N/A
**Location:** Darkmeyer (Sins of the Father quest)
**Requirements:** 52+ Agility
**Steps:**
1. Enter Hallowed Sepulchre
2. Navigate obstacle floors (5 floors)
3. Loot coffins for rewards
4. Record Agility XP and loot
**Expected Tick Data:**
- Best Agility XP/hr at 92+ Agility
- 5 floors, each harder than the last
- Hallowed equipment from rewards (ring, graceful recolor)
- Timer per floor (must complete before time runs out)
**Verification:**
- XP rates match level brackets
- Loot tables correct
**ScapeAPI Equivalent:**
```
# Hallowed Sepulchre
# Agility obstacle course
# Loot coffins for rewards
```

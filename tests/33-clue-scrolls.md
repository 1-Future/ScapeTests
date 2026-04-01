# Clue Scroll Tests

## Overview
Clue scrolls (treasure trails) are multi-step puzzles with increasing difficulty tiers. Each step requires solving a clue to find the next location. Final rewards come from a loot casket. This file tests clue types, step mechanics, and reward structure.

## Prerequisites
- Various skill levels for clue requirements
- Equipment for emote clues
- Quest completions for certain steps
- Clue scrolls from monster drops or skilling

---

## Tests

### TEST-3301: Clue Tier Drop Rates
**Category:** Obtaining
**ScapeAPI Command:** `attack`
**Location:** Various monsters
**Requirements:** None
**Steps:**
1. Kill monsters that drop clue scrolls
2. Track clue scroll drops over 500+ kills
3. Record drop rates per tier
**Expected Tick Data:**
- Beginner: common from low-level monsters
- Easy: ~1/128 from guards, men
- Medium: ~1/256 from various monsters
- Hard: ~1/128 from hellhounds, dragons
- Elite: ~1/200-500 from bosses and high-level content
- Master: constructed from lower-tier clues, not directly dropped
**Verification:**
- Drop rates match known values (within statistical margin)
- Only one clue per tier held at a time (unless using clue box)
**ScapeAPI Equivalent:**
```
attack guard
# ~1/128 chance for easy clue
```

### TEST-3302: Coordinate Clue Step
**Category:** Clue Types
**ScapeAPI Command:** `pos`
**Location:** Coordinates specified by clue
**Requirements:** Spade, sextant (or chart)
**Steps:**
1. Read coordinate clue (e.g., 00.05 S, 01.13 E)
2. Navigate to the coordinates
3. Dig with spade
4. Receive next clue or casket
**Expected Tick Data:**
- Coordinate system: degrees and minutes from observatory
- Must stand on exact tile and dig
- Dig action: 2 ticks
- Next clue or casket appears in inventory
- May trigger a combat encounter (wizard/double agent)
**Verification:**
- Correct tile for coordinates
- Dig produces correct result
**ScapeAPI Equivalent:**
```
# Navigate to clue coordinates
pos
# Dig at correct tile
# Receive next step or casket
```

### TEST-3303: Emote Clue Step
**Category:** Clue Types
**ScapeAPI Command:** `emote`
**Location:** Specified by clue
**Requirements:** Specific equipment items
**Steps:**
1. Read emote clue (wear X, Y, Z and perform emote at location)
2. Equip required items
3. Travel to location
4. Perform the emote
5. Uri NPC appears, talk to complete step
**Expected Tick Data:**
- Must wear EXACT items listed
- Must be at exact location
- Perform specified emote
- Uri appears after correct emote (1-2 ticks)
- Double agent may attack first (medium+ clues)
**Verification:**
- Equipment check correct
- Location check correct
- Uri spawn on correct emote
**ScapeAPI Equivalent:**
```
equip specified items
emote specified_emote
# Uri appears
# Talk to Uri for next step
```

### TEST-3304: Puzzle Box Solving
**Category:** Clue Types
**ScapeAPI Command:** N/A
**Location:** Various NPCs
**Requirements:** Active clue with puzzle step
**Steps:**
1. Talk to NPC who gives puzzle box
2. Solve the 5x5 sliding puzzle
3. Return solved puzzle to NPC
**Expected Tick Data:**
- 5x5 sliding puzzle (24 tiles + 1 empty)
- Must be solved to progress
- Puzzle solution is instant on completion
- NPC accepts solved puzzle and gives next step
**Verification:**
- Puzzle completion triggers next step
- Cannot skip puzzle
**ScapeAPI Equivalent:**
```
# Solve sliding puzzle
# Return to NPC for next step
```

### TEST-3305: Casket Loot Table (Easy)
**Category:** Rewards
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** Completed easy clue
**Steps:**
1. Complete all steps of an easy clue
2. Open the reward casket
3. Record loot (2-4 items per casket)
**Expected Tick Data:**
- Easy casket: 2-4 items
- Possible rewards: rune armor, trimmed armor, pages, god items
- Unique items: various god-themed equipment
- No mega-rare items on easy tier
**Verification:**
- 2-4 items per casket
- Items from correct tier's loot table
**ScapeAPI Equivalent:**
```
# Open easy casket
inventory
# 2-4 reward items
```

### TEST-3306: Hard Clue Unique Rewards
**Category:** Rewards
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** Completed hard clue
**Steps:**
1. Complete hard clue scroll
2. Open reward casket
3. Record any unique items
**Expected Tick Data:**
- Hard casket: 4-6 items
- Uniques: gilded armor, 3rd age pieces, robin hood hat
- 3rd age: ~1/211,000 chance per roll
- Robin hood hat: ~1/1,000
- Each item is a separate roll
**Verification:**
- 4-6 items per casket
- Unique drop rates match known values
**ScapeAPI Equivalent:**
```
# Open hard casket
inventory
# 4-6 reward items
# Possible uniques
```

### TEST-3307: Master Clue Construction
**Category:** Obtaining
**ScapeAPI Command:** N/A
**Location:** Watson (Hosidius)
**Requirements:** 1 each of easy, medium, hard, elite completed clue
**Steps:**
1. Complete one clue of each tier (easy, medium, hard, elite)
2. Give Watson one scroll of each tier
3. Receive master clue scroll
**Expected Tick Data:**
- Requires 1 completed clue of each tier
- Watson combines them into master clue
- Master clues: hardest tier, best rewards
- 6-8 steps per master clue
**Verification:**
- One of each tier required
- Master clue received
**ScapeAPI Equivalent:**
```
# Give Watson 1 easy + 1 medium + 1 hard + 1 elite
# Receive master clue
```

### TEST-3308: Cryptic Clue Step
**Category:** Clue Types
**ScapeAPI Command:** N/A
**Location:** Described by riddle
**Requirements:** Interpretation of cryptic text
**Steps:**
1. Read cryptic clue (riddle describing a location/NPC)
2. Decode the clue to find the location
3. Dig, talk to NPC, or search object at the location
**Expected Tick Data:**
- Cryptic clues describe locations in riddle form
- Must figure out where/what to interact with
- Interaction: dig, search, or talk
- Correct interaction yields next step
**Verification:**
- Correct location identified
- Correct interaction performed
**ScapeAPI Equivalent:**
```
# Decode cryptic clue
# Travel to location
# Perform correct interaction
```

### TEST-3309: Anagram Clue Step
**Category:** Clue Types
**ScapeAPI Command:** N/A
**Location:** NPC identified by anagram
**Requirements:** None
**Steps:**
1. Read anagram (scrambled NPC name)
2. Unscramble to find NPC name
3. Talk to the NPC
4. Answer challenge question or receive puzzle
**Expected Tick Data:**
- Anagram decodes to an NPC name
- Talk to NPC for next step
- May require answering a numerical question
- Question answer is always a specific number (lookup required)
**Verification:**
- Correct NPC identified
- Challenge question answered correctly
**ScapeAPI Equivalent:**
```
# Unscramble anagram
# Talk to NPC
# Answer challenge question
```

### TEST-3310: Stacking Clue Scrolls (Clue Box)
**Category:** Management
**ScapeAPI Command:** `inventory`
**Location:** Any area
**Requirements:** Clue scroll, clue box
**Steps:**
1. Obtain an easy clue scroll
2. Try to obtain a second easy clue (cannot hold 2 of same tier)
3. Use a clue box to store one
4. Obtain second easy clue
**Expected Tick Data:**
- Default: can only hold 1 clue per tier
- "You already have an easy clue scroll"
- Clue box: stores one clue, protects it on death
- With clue box: can hold 2 of same tier
**Verification:**
- 1 clue per tier limit
- Clue box bypasses limit
**ScapeAPI Equivalent:**
```
# Cannot hold 2 of same tier
# Clue box allows storing an extra
```

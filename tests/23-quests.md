# Quest Tests

## Overview
Quests are narrative-driven tasks with skill requirements, item requirements, and step-by-step objectives. Completing quests unlocks areas, items, and quest points. This file tests quest requirement checking, step progression, reward distribution, and quest point tracking.

## Prerequisites
- Various skill levels depending on quest
- Quest-specific items
- Ability to travel to quest locations

---

## Tests

### TEST-2301: Quest Requirement Check (Skill)
**Category:** Requirements
**ScapeAPI Command:** N/A
**Location:** Quest journal
**Requirements:** None

**Steps:**
1. Open quest journal
2. Click a quest with skill requirements (e.g., Dragon Slayer: 32 QP)
3. Check requirements panel
4. Verify unmet requirements are highlighted red, met are green

**Expected Tick Data:**
- Requirements panel shows all skill, quest, and item requirements
- Unmet: red text, Met: green text
- Partial: some green, some red
- Cannot start quest until all requirements met (some quests allow early start)

**Verification:**
- Requirement colors match player stats
- Cannot begin quest with unmet hard requirements

**ScapeAPI Equivalent:**
```
# Check quest requirements
# Skill levels compared against quest minimums
```

---

### TEST-2302: Quest Point Award
**Category:** Rewards
**ScapeAPI Command:** N/A
**Location:** Quest completion
**Requirements:** Complete a quest

**Steps:**
1. Record current quest points
2. Complete a quest (e.g., Cook's Assistant: 1 QP)
3. Record new quest points
4. Verify increase matches quest reward

**Expected Tick Data:**
- Quest points awarded on quest completion tick
- Cook's Assistant: 1 QP
- Dragon Slayer: 2 QP
- Total possible QP: 293 (as of current OSRS)
- QP used as requirements for other quests and content

**Verification:**
- QP increase matches quest reward exactly
- Total QP updates immediately
- QP requirement checks use new total

**ScapeAPI Equivalent:**
```
# Complete quest
# QP increased by reward amount
```

---

### TEST-2303: Quest XP Reward
**Category:** Rewards
**ScapeAPI Command:** `skills`
**Location:** Quest completion
**Requirements:** Complete a quest

**Steps:**
1. Record current XP in relevant skills
2. Complete a quest with XP rewards
3. Verify XP gains match quest reward

**Expected Tick Data:**
- Waterfall Quest: 13,750 Attack XP + 13,750 Strength XP
- Monkey Madness: 35,000 Attack and Defence XP + 20,000 Strength and Hitpoints XP
- XP applied on quest completion tick
- Some quests offer choice of skill for XP lamp

**Verification:**
- XP rewards match quest data exactly
- Applied to correct skills
- XP lamps from quests work as expected

**ScapeAPI Equivalent:**
```
skills
# Before quest completion
# Complete quest
skills
# XP increased by quest reward amounts
```

---

### TEST-2304: Quest Step Progression
**Category:** Steps
**ScapeAPI Command:** N/A
**Location:** Various quest locations
**Requirements:** Active quest

**Steps:**
1. Start a quest by talking to the quest NPC
2. Complete step 1 (e.g., fetch an item)
3. Open quest journal, verify step 1 is crossed off
4. Proceed to step 2
5. Track progression through the journal

**Expected Tick Data:**
- Quest journal updates in real time as steps complete
- Completed steps: crossed out or marked green
- Current step: highlighted with hint text
- Quest helper plugin can show step-by-step overlay

**Verification:**
- Journal accurately reflects progress
- Steps complete in correct order
- Cannot skip steps (most quests are linear)

**ScapeAPI Equivalent:**
```
# Quest journal tracks progress
# Steps marked as complete
```

---

### TEST-2305: Quest Item Requirement
**Category:** Requirements
**ScapeAPI Command:** `inventory`
**Location:** Quest NPC
**Requirements:** Items needed for quest

**Steps:**
1. Talk to a quest NPC that requires an item
2. Without the item: NPC dialogue tells you to get it
3. With the item: quest progresses

**Expected Tick Data:**
- NPC checks inventory for required items
- Item consumed on use (removed from inventory)
- Some items only need to be shown (not consumed)
- Quest items often untradeable
- Some items must be obtained during the quest

**Verification:**
- Item check is correct (has vs doesn't have)
- Item consumed when appropriate
- Correct dialogue for each state

**ScapeAPI Equivalent:**
```
inventory
# Check for quest items
# Talk to NPC with items in inventory
```

---

### TEST-2306: Quest Unlock Verification
**Category:** Unlocks
**ScapeAPI Command:** N/A
**Location:** Content unlocked by quest
**Requirements:** Quest completion

**Steps:**
1. Before quest: try to access locked content (area, NPC, item)
2. Verify access denied
3. Complete quest
4. Access the content successfully

**Expected Tick Data:**
- Locked content: area barrier, NPC refusal, item cannot be equipped
- After quest: barrier removed, NPC cooperates, item equippable
- Some unlocks are partial (progressive quest series)

**Verification:**
- Content locked before quest
- Content available after quest
- Correct quest specified for the unlock

**ScapeAPI Equivalent:**
```
# Before quest: cannot access area
# After quest: access granted
```

---

### TEST-2307: Quest Combat Encounter
**Category:** Quest Combat
**ScapeAPI Command:** `attack`
**Location:** Quest boss/combat area
**Requirements:** Combat gear, quest progress

**Steps:**
1. Reach a quest combat stage
2. Fight the quest boss/enemy
3. Record combat mechanics
4. Complete the fight

**Expected Tick Data:**
- Quest bosses may have unique mechanics
- Some quest bosses scale with player level
- Safe death in some quest instances (items kept)
- Quest boss may require specific items/strategies
- Completion advances quest

**Verification:**
- Quest boss mechanics function correctly
- Death rules for the quest instance
- Progression on defeat of quest boss

**ScapeAPI Equivalent:**
```
attack quest_boss
# Quest-specific mechanics
# Defeat advances quest
```

---

### TEST-2308: Quest Series/Chain
**Category:** Series
**ScapeAPI Command:** N/A
**Location:** Quest journal
**Requirements:** None

**Steps:**
1. Check quest chain order (e.g., Elf quest series)
2. Try to start a later quest without completing earlier ones
3. Verify prerequisite enforcement

**Expected Tick Data:**
- Quest chains: each quest requires completion of previous ones
- Elf series: Plague City -> Biohazard -> Underground Pass -> Regicide -> Roving Elves -> MEP1 -> MEP2 -> SOTE
- Cannot start later quests without earlier completion
- Quest journal shows chain relationships

**Verification:**
- Prerequisite quests enforced
- Cannot bypass quest order
- Journal correctly shows chain status

**ScapeAPI Equivalent:**
```
# Quest chain requirements enforced
# Must complete in order
```

---

### TEST-2309: Miniquest Completion
**Category:** Miniquests
**ScapeAPI Command:** N/A
**Location:** Various
**Requirements:** Varies by miniquest

**Steps:**
1. Complete a miniquest (e.g., Architectural Alliance, Alfred Grimhand's Barcrawl)
2. Record reward
3. Verify completion status

**Expected Tick Data:**
- Miniquests: shorter than full quests, no quest points
- Tracked separately in the quest journal
- Still provide rewards (XP, items, unlocks)
- Some are prerequisites for other content

**Verification:**
- Miniquest tracked in journal
- Rewards granted on completion
- No quest points awarded

**ScapeAPI Equivalent:**
```
# Complete miniquest
# Reward granted (XP, items, unlocks)
# No quest points
```

---

### TEST-2310: Boostable Quest Requirements
**Category:** Requirements
**ScapeAPI Command:** `drink`
**Location:** Quest with boostable skill requirements
**Requirements:** Boosting potion

**Steps:**
1. Have a skill level 2 below a quest requirement
2. Drink a potion to boost above the requirement
3. Attempt to start/progress the quest
4. Record whether the boosted level is accepted

**Expected Tick Data:**
- Many quest skill requirements are boostable
- Example: 70 Agility required, 68 base + stew boost = passes
- Some requirements are NOT boostable (clearly marked in wiki)
- Boost must be active at the moment of the skill check

**Verification:**
- Boostable requirements accept temporary boosts
- Non-boostable requirements reject boosts
- Boost must be active at check time

**ScapeAPI Equivalent:**
```
drink spicy stew
# +5 boost to a skill
# Attempt quest requirement check
# If boostable: passes
```

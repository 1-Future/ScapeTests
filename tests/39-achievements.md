# Achievement Diary Tests

## Overview
Achievement diaries are regional task lists with four tiers (Easy, Medium, Hard, Elite). Completing a tier unlocks permanent rewards for that region. This file tests diary requirements, completion mechanics, and rewards.

## Prerequisites
- Various skill levels depending on diary tier
- Quest completions for some tasks
- Access to diary regions

---

## Tests

### TEST-3901: Diary Task Completion
**Category:** Task System
**ScapeAPI Command:** N/A
**Location:** Various diary regions
**Requirements:** Skills for the task
**Steps:**
1. Open Achievement Diary interface
2. Select a region (e.g., Varrock)
3. Complete an easy task (e.g., mine some essence)
4. Verify task is checked off
**Expected Tick Data:**
- Task completes when the action is performed
- Check mark appears in the diary
- Some tasks are one-time (e.g., defeat a boss)
- Some tasks are repeatable actions (e.g., mine ore)
- Progress tracked automatically
**Verification:**
- Task marked as complete after performing action
- Progress saved permanently
**ScapeAPI Equivalent:**
```
# Perform diary task
# Task checked off in diary
```

### TEST-3902: Diary Tier Completion Rewards
**Category:** Rewards
**ScapeAPI Command:** N/A
**Location:** Diary NPC
**Requirements:** All tasks in a tier completed
**Steps:**
1. Complete all easy tasks for a diary (e.g., Lumbridge/Draynor)
2. Talk to diary NPC to claim reward
3. Receive diary item and permanent perks
**Expected Tick Data:**
- Easy: basic diary item, minor perks
- Medium: upgraded item, better perks
- Hard: further upgrade, strong perks
- Elite: best perks for the region
- Perks are permanent and passive
- Diary item can be equipped (stats vary by tier)
**Verification:**
- All tasks required for tier completion
- Diary NPC gives reward
- Perks apply immediately
**ScapeAPI Equivalent:**
```
# Complete all easy tasks
# Talk to NPC
# Receive diary item + perks
```

### TEST-3903: Varrock Diary Rewards
**Category:** Region Rewards
**ScapeAPI Command:** N/A
**Location:** Varrock
**Requirements:** Varrock diary completion
**Steps:**
1. Complete Varrock easy diary
2. Record reward: 15 daily battlestaves from Zaff
3. Complete medium: 30 daily battlestaves
4. Hard: 60, Elite: 120
**Expected Tick Data:**
- Varrock diary rewards stack with tier
- Battlestaff discount: significant daily profit
- Other perks: cooking range bonus, GE slots, etc.
- Rewards are cumulative (higher tier includes all lower)
**Verification:**
- Correct number of battlestaves per tier
- Cumulative rewards
**ScapeAPI Equivalent:**
```
# Varrock easy: 15 daily battlestaves
# Medium: 30, Hard: 60, Elite: 120
```

### TEST-3904: Kandarin Diary (Bolt Spec Bonus)
**Category:** Region Rewards
**ScapeAPI Command:** N/A
**Location:** Kandarin region
**Requirements:** Kandarin hard diary
**Steps:**
1. Complete Kandarin hard diary
2. Verify bolt special effect chance increase
3. Test with enchanted bolts in combat
**Expected Tick Data:**
- Kandarin hard: bolt spec chance increased from 6% to 11%
- Significant boost for crossbow users
- Applies everywhere (not just in Kandarin)
- Passive permanent effect
**Verification:**
- Bolt proc rate ~11% with diary (vs ~6% without)
- Statistical verification over 500+ attacks
**ScapeAPI Equivalent:**
```
# With Kandarin hard diary:
# Bolt spec chance: 11% (up from 6%)
```

### TEST-3905: Lumbridge/Draynor Diary
**Category:** Region Rewards
**ScapeAPI Command:** N/A
**Location:** Lumbridge/Draynor region
**Requirements:** Diary tasks
**Steps:**
1. Complete diary tiers
2. Record rewards per tier
**Expected Tick Data:**
- Easy: Explorer's ring 1 (30 run energy restore/day)
- Medium: Explorer's ring 2 (50% more Tears of Guthix XP)
- Hard: Explorer's ring 3 (unlimited teleports to cabbage patch)
- Elite: Explorer's ring 4 (30 daily alchs for free)
**Verification:**
- Ring tier matches diary completion
- Perks function correctly
**ScapeAPI Equivalent:**
```
# Explorer's ring perks
# Vary by diary tier
```

### TEST-3906: Diary Skill Requirement Check
**Category:** Requirements
**ScapeAPI Command:** `skills`
**Location:** Diary interface
**Requirements:** Various skills
**Steps:**
1. Check a hard diary task requirement (e.g., 75 Smithing)
2. Verify you can/cannot complete based on level
3. Boosted levels may work for some tasks
**Expected Tick Data:**
- Diary tasks have skill, quest, and item requirements
- Some tasks are boostable (temporary skill boosts count)
- Some are NOT boostable (must have base level)
- Interface shows requirements with green/red
**Verification:**
- Boostable tasks accept temporary boosts
- Non-boostable tasks require base level
**ScapeAPI Equivalent:**
```
skills
# Check levels against diary requirements
# Boostable tasks can use potions/stews
```

### TEST-3907: Combat Achievement System
**Category:** Combat Achievements
**ScapeAPI Command:** N/A
**Location:** Combat achievements interface
**Requirements:** Various boss kills with conditions
**Steps:**
1. Open combat achievements
2. Complete a task (e.g., "Kill Vorkath without taking damage from acid")
3. Verify completion and points
**Expected Tick Data:**
- Combat achievements: boss-specific challenges
- Tiers: Easy, Medium, Hard, Elite, Master, Grandmaster
- Points unlock rewards (slayer helm recolors, ring imbues)
- Each achievement is a specific boss challenge with conditions
**Verification:**
- Achievement tracked on completion
- Points awarded correctly
- Rewards unlockable with points
**ScapeAPI Equivalent:**
```
# Complete combat achievement
# Points earned
# Unlock rewards
```

### TEST-3908: Achievement Diary Lamp Rewards
**Category:** Rewards
**ScapeAPI Command:** `skills`
**Location:** Diary NPC
**Requirements:** Diary tier completion
**Steps:**
1. Complete diary tier
2. Receive antique lamp
3. Use lamp on chosen skill
4. Record XP granted
**Expected Tick Data:**
- Easy lamp: level * 300 XP
- Medium lamp: level * 1000 XP
- Hard lamp: level * 5000 XP
- Elite lamp: level * 10000 XP (or 50,000 flat)
- Can choose any skill
**Verification:**
- XP amount matches tier * level
- Skill choice available
**ScapeAPI Equivalent:**
```
# Use diary lamp on skill
# XP = level * multiplier based on tier
```

### TEST-3909: Diary Perk Activation Check
**Category:** Perks
**ScapeAPI Command:** N/A
**Location:** Various
**Requirements:** Diary completion
**Steps:**
1. Complete a diary perk (e.g., Ardougne medium: +10% pickpocket success)
2. Test the perk by pickpocketing
3. Record success rate vs pre-diary
**Expected Tick Data:**
- Ardougne medium: +10% pickpocket success in Ardougne
- Perk is passive and permanent
- Works anywhere in the diary region
- Some perks work globally (Kandarin bolt spec)
**Verification:**
- Success rate increased by expected amount
- Perk is always active
**ScapeAPI Equivalent:**
```
# With Ardougne medium diary:
pickpocket knight
# +10% success rate
```

### TEST-3910: All Diary Completion (Achievement Cape)
**Category:** Achievement
**ScapeAPI Command:** N/A
**Location:** Achievement diary NPC
**Requirements:** ALL diary tiers complete
**Steps:**
1. Complete all achievement diary tiers (all regions, all tiers)
2. Purchase achievement diary cape
3. Record cape perks
**Expected Tick Data:**
- All diaries complete: achievement diary cape available
- Cape has all diary perks built in
- Additional teleports to diary NPCs
- One of the rarest capes in the game
**Verification:**
- All diaries required
- Cape provides all perks
**ScapeAPI Equivalent:**
```
# All diaries complete
# Achievement diary cape available
# All perks consolidated
```

# Random Event Tests

## Overview
Random events are NPC encounters that appear during gameplay. They are personal (only you can see your random event NPC) and provide small rewards. This file tests event triggers, NPC behavior, and reward mechanics.

## Prerequisites
- Active gameplay (skilling or combat)
- No specific stats required

---

## Tests

### TEST-3401: Random Event NPC Spawn
**Category:** Triggers
**ScapeAPI Command:** `nearby`
**Location:** Any area during active gameplay
**Requirements:** None
**Steps:**
1. Perform any repetitive action (fishing, woodcutting, combat)
2. Wait for a random event NPC to appear
3. Record time until spawn
**Expected Tick Data:**
- Random event chance per tick while actively playing
- Approximately 1 event per 30-60 minutes
- NPC appears adjacent to player with chat bubble
- Only the targeted player can see and interact with the NPC
- NPC calls player by name
**Verification:**
- Spawn rate approximately 1 per 30-60 minutes
- NPC is personal (invisible to others)
**ScapeAPI Equivalent:**
```
# Random event NPC appears
nearby
# Personal NPC visible only to you
```

### TEST-3402: Genie Random Event (XP Lamp)
**Category:** Event Types
**ScapeAPI Command:** N/A
**Location:** Anywhere
**Requirements:** None
**Steps:**
1. Genie appears
2. Talk to Genie
3. Receive XP lamp
4. Use lamp on any skill
**Expected Tick Data:**
- Genie gives XP lamp worth level * 10 for chosen skill
- Can choose any skill
- Must interact to receive lamp
- If ignored, Genie disappears after ~2 minutes
**Verification:**
- Lamp XP = chosen_skill_level * 10
- Choice of any skill
**ScapeAPI Equivalent:**
```
# Genie appears
# Talk to receive lamp
# Use lamp on skill for level * 10 XP
```

### TEST-3403: Maze Random Event
**Category:** Event Types
**ScapeAPI Command:** N/A
**Location:** Teleported to maze area
**Requirements:** None
**Steps:**
1. Mysterious Old Man appears
2. Accept teleport to maze
3. Navigate maze to reach center
4. Collect reward
**Expected Tick Data:**
- Teleported to small maze instance
- Must navigate to the center
- Reward: coins, items, or XP
- Can teleport out at any time (forfeit reward)
**Verification:**
- Maze is navigable
- Reward given on completion
**ScapeAPI Equivalent:**
```
# Teleported to maze
# Navigate to center
# Collect reward
```

### TEST-3404: Drill Demon Random Event
**Category:** Event Types
**ScapeAPI Command:** N/A
**Location:** Teleported to drill area
**Requirements:** None
**Steps:**
1. Sergeant Damien appears
2. Accept teleport to drill area
3. Perform requested emotes in order
4. Complete drill for reward
**Expected Tick Data:**
- Must perform 4 exercises (emotes) in correct order
- Exercises shown on signs
- Complete correctly for reward
- Reward: camo outfit pieces, XP, or coins
**Verification:**
- Correct emotes must be performed in order
- Reward given on completion
**ScapeAPI Equivalent:**
```
# Perform requested emotes in order
emote jog
emote situp
emote pushup
emote starjump
# Complete for reward
```

### TEST-3405: Evil Bob Random Event
**Category:** Event Types
**ScapeAPI Command:** N/A
**Location:** Teleported to ScapeRune
**Requirements:** None
**Steps:**
1. Evil Bob appears
2. Teleported to ScapeRune island
3. Catch and cook fish to put Evil Bob to sleep
4. Use portal to escape
**Expected Tick Data:**
- Must identify correct fishing spot (matching the statue)
- Cook the fish on the fire
- Feed to Evil Bob
- Use portal when Bob falls asleep
**Verification:**
- Correct fishing spot identified
- Cooking and feeding mechanics work
- Portal teleports back to original location
**ScapeAPI Equivalent:**
```
# Evil Bob random event
# Fish, cook, feed, escape
```

### TEST-3406: Certers/Strange Plant Random Event
**Category:** Event Types
**ScapeAPI Command:** N/A
**Location:** Anywhere
**Requirements:** None
**Steps:**
1. Strange plant grows near player
2. Pick the fruit before it despawns
3. Receive a fruit item
**Expected Tick Data:**
- Strange plant spawns near player
- Must pick within ~30 seconds
- Gives a strange fruit (restores run energy)
- If ignored: plant despawns
**Verification:**
- Plant despawns after timer
- Fruit received on pick
**ScapeAPI Equivalent:**
```
# Strange plant appears
# Pick for strange fruit
```

### TEST-3407: Random Event Dismiss
**Category:** Interaction
**ScapeAPI Command:** N/A
**Location:** Anywhere
**Requirements:** Active random event
**Steps:**
1. Random event NPC appears
2. Right-click and select "Dismiss"
3. NPC disappears
**Expected Tick Data:**
- Dismiss: NPC disappears immediately (1 tick)
- No reward given
- No penalty for dismissing
- NPC was personal (invisible to others)
**Verification:**
- Dismiss is instant
- No penalty
**ScapeAPI Equivalent:**
```
# Dismiss random event NPC
# NPC disappears, no reward
```

### TEST-3408: Rick Turpentine (Security Event)
**Category:** Event Types
**ScapeAPI Command:** N/A
**Location:** Anywhere
**Requirements:** None
**Steps:**
1. Rick Turpentine appears
2. Talk to him
3. Answer security questions correctly
4. Receive reward
**Expected Tick Data:**
- Security-themed random event
- Questions about account security
- Reward: security book or small XP/coins
- Educational purpose
**Verification:**
- Questions and answers correct
- Reward given on completion
**ScapeAPI Equivalent:**
```
# Security random event
# Answer questions for reward
```

### TEST-3409: Sandwich Lady Random Event
**Category:** Event Types
**ScapeAPI Command:** N/A
**Location:** Anywhere
**Requirements:** None
**Steps:**
1. Sandwich Lady appears
2. She offers a tray of food
3. Select the correct food item she asks for
4. Receive the food item
**Expected Tick Data:**
- Must select the correct item from the tray
- Wrong choice: teleported to random location
- Correct choice: receive the food item
- Food items: triangle sandwich, baguette, etc.
**Verification:**
- Correct selection gives food item
- Wrong selection teleports player
**ScapeAPI Equivalent:**
```
# Sandwich Lady event
# Select correct food item
# Receive food reward
```

### TEST-3410: Quiz Master Random Event
**Category:** Event Types
**ScapeAPI Command:** N/A
**Location:** Anywhere
**Requirements:** None
**Steps:**
1. Quiz Master appears
2. Teleported to quiz area
3. Answer trivia questions (identify which item doesn't belong)
4. Receive reward
**Expected Tick Data:**
- Multiple choice questions about OSRS items
- "Which of these is not a [category]?"
- Correct answers: progress to next question
- Wrong answers: must retry
- Reward on completion: mystery box (random item)
**Verification:**
- Questions have correct answers
- Reward given on completion
**ScapeAPI Equivalent:**
```
# Quiz Master event
# Answer trivia
# Receive mystery box
```

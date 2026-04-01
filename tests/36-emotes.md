# Emote Tests

## Overview
Emotes are player animations triggered from the emote tab. Some are available by default, others are unlocked through quests, achievements, or holiday events. This file tests emote activation, animation timing, and unlock conditions.

## Prerequisites
- Various quest completions for locked emotes
- Holiday event completions for seasonal emotes
- Stronghold of Security completion for free emotes

---

## Tests

### TEST-3601: Default Emote Activation
**Category:** Basic Emotes
**ScapeAPI Command:** `emote`
**Location:** Any area
**Requirements:** None
**Steps:**
1. Open emote tab
2. Perform "Wave" emote
3. Record animation ID and duration
**Expected Tick Data:**
- Wave animation: ~4 ticks duration
- Player character performs wave animation
- Visible to nearby players
- Cannot move during emote animation
- Can be cancelled by clicking elsewhere
**Verification:**
- Animation plays correctly
- Duration matches expected ticks
- Visible to others
**ScapeAPI Equivalent:**
```
emote wave
# Wave animation plays for ~4 ticks
```

### TEST-3602: Stronghold of Security Emotes
**Category:** Unlockable
**ScapeAPI Command:** `emote`
**Location:** Any area
**Requirements:** Stronghold of Security completion
**Steps:**
1. Complete Stronghold of Security (4 floors)
2. Unlock emotes: Head Bang, Idea, Stomp, Flap
3. Verify emotes available in emote tab
**Expected Tick Data:**
- Floor 1: Head Bang unlock
- Floor 2: Idea unlock
- Floor 3: Stomp unlock
- Floor 4: Flap unlock
- Each floor completion unlocks one emote
**Verification:**
- Emotes locked before completing floors
- Unlocked after completing respective floor
**ScapeAPI Equivalent:**
```
emote head bang
# Available after Stronghold floor 1
```

### TEST-3603: Skillcape Emote
**Category:** Achievement Emotes
**ScapeAPI Command:** `emote`
**Location:** Any area
**Requirements:** 99 in any skill, skillcape equipped
**Steps:**
1. Equip a skillcape (99 in that skill)
2. Perform the skillcape emote
3. Record unique animation
**Expected Tick Data:**
- Each skillcape has a unique emote animation
- Must have the cape equipped to perform
- Animation: 6-10 ticks depending on cape
- Impressive visual effects (particles, movements)
**Verification:**
- Unique animation per skillcape
- Cape must be equipped
**ScapeAPI Equivalent:**
```
equip mining cape
emote skillcape
# Unique mining cape animation
```

### TEST-3604: Quest-Locked Emote
**Category:** Unlockable
**ScapeAPI Command:** `emote`
**Location:** Any area
**Requirements:** Specific quest completion
**Steps:**
1. Verify emote is locked before quest
2. Complete the quest
3. Verify emote is now available
**Expected Tick Data:**
- Some emotes require quest completion
- Unlock is permanent (does not reset)
- Emote tab shows locked emotes as grayed out or hidden
**Verification:**
- Locked before quest
- Unlocked permanently after quest
**ScapeAPI Equivalent:**
```
emote zombie walk
# Requires quest completion to unlock
```

### TEST-3605: Holiday Event Emote
**Category:** Seasonal
**ScapeAPI Command:** `emote`
**Location:** Any area
**Requirements:** Holiday event completion
**Steps:**
1. Complete a holiday event (Christmas, Easter, Halloween)
2. Receive holiday-exclusive emote
3. Verify emote available permanently after event
**Expected Tick Data:**
- Holiday emotes: unlocked during seasonal events
- Available permanently after unlocking
- Includes: Trick, Zombie Dance, Scared, etc.
- Cannot be obtained outside the event window
**Verification:**
- Holiday emote permanently available
- Cannot unlock after event ends (for new accounts)
**ScapeAPI Equivalent:**
```
emote trick
# Holiday event exclusive emote
```

### TEST-3606: Emote Clue Requirement
**Category:** Clue Interaction
**ScapeAPI Command:** `emote`
**Location:** Clue scroll location
**Requirements:** Active emote clue step
**Steps:**
1. Have an emote clue step active
2. Wear required equipment
3. Go to specified location
4. Perform specified emote
5. Verify Uri NPC appears
**Expected Tick Data:**
- Must perform exact emote specified by clue
- Equipment check occurs alongside emote
- Uri appears 1-2 ticks after correct emote
- Wrong emote or equipment: nothing happens
**Verification:**
- Correct emote + equipment + location = Uri
- Incorrect combination = nothing
**ScapeAPI Equivalent:**
```
emote cry
# At correct location with correct gear
# Uri appears for clue step
```

### TEST-3607: Emote Tab Organization
**Category:** Interface
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** None
**Steps:**
1. Open emote tab
2. Count available emotes
3. Note locked vs unlocked
**Expected Tick Data:**
- Default emotes: ~20 (available to all players)
- Unlockable emotes: ~30 more from various sources
- Emotes organized in tab by category
- Locked emotes may be hidden or grayed out
**Verification:**
- Correct emote count
- Locked/unlocked status accurate
**ScapeAPI Equivalent:**
```
emote
# Lists available emotes
```

### TEST-3608: Multiple Emote Cancellation
**Category:** Animation
**ScapeAPI Command:** `emote`
**Location:** Any area
**Requirements:** None
**Steps:**
1. Perform a long emote (dance)
2. Before it finishes, click to walk
3. Verify emote is cancelled
**Expected Tick Data:**
- Emotes can be cancelled by movement
- Walking cancels the emote animation
- Cannot perform two emotes simultaneously
- Starting a new emote cancels the current one
**Verification:**
- Movement cancels emote
- New emote replaces current
**ScapeAPI Equivalent:**
```
emote dance
# Walking cancels the dance
n
# Dance cancelled, walking begins
```

### TEST-3609: Sitting/Resting Emote
**Category:** Special Emotes
**ScapeAPI Command:** `emote`
**Location:** Any area
**Requirements:** Rest emote unlocked (Stronghold or default)
**Steps:**
1. Perform rest/sit emote
2. Record run energy restoration rate while resting
3. Compare with standing restoration rate
**Expected Tick Data:**
- Rest emote: player sits down
- Run energy restores 2x faster while resting
- Cannot rest in combat
- Standing up cancels rest
- Any action cancels rest
**Verification:**
- 2x energy restoration while resting
- Movement cancels rest
**ScapeAPI Equivalent:**
```
emote rest
energy
# Energy restores 2x faster
# Walk to cancel rest
```

### TEST-3610: Air Guitar Emote
**Category:** Achievement Emotes
**ScapeAPI Command:** `emote`
**Location:** Any area
**Requirements:** 500 music tracks unlocked
**Steps:**
1. Unlock 500+ music tracks
2. Air guitar emote becomes available
3. Perform air guitar
**Expected Tick Data:**
- Requires 500 music tracks unlocked
- Unique animation with electric guitar visual
- Achievement-based unlock
- Permanent once unlocked
**Verification:**
- Locked below 500 tracks
- Unlocked at 500+
- Unique animation
**ScapeAPI Equivalent:**
```
emote air guitar
# Available after 500 music tracks unlocked
```

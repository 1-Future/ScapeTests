# Music and Audio Tests

## Overview
OSRS has area-based music tracks that unlock as players explore. Each region has assigned tracks. This file tests track unlocking, area-based playback, and the music list.

## Prerequisites
- Access to various world regions
- No specific stats required for most tests

---

## Tests

### TEST-3501: Area-Based Music Change
**Category:** Music
**ScapeAPI Command:** `pos`
**Location:** Various areas
**Requirements:** None
**Steps:**
1. Walk from Lumbridge to Varrock
2. Note music track changes as you cross area boundaries
3. Record which track plays in each area
**Expected Tick Data:**
- Music changes when crossing area boundaries
- Transition is instant (no crossfade in classic OSRS)
- Each area has 1 assigned track
- Some areas share tracks
**Verification:**
- Correct track plays for each area
- Track changes on boundary crossing
**ScapeAPI Equivalent:**
```
pos
# Music track based on current area
```

### TEST-3502: Music Track Unlocking
**Category:** Unlocking
**ScapeAPI Command:** N/A
**Location:** New area (unvisited)
**Requirements:** None
**Steps:**
1. Visit an area for the first time
2. Record "Music track unlocked" message
3. Check music list for the new track
**Expected Tick Data:**
- Track unlocked on first visit to its area
- Chat message: "You have unlocked a new music track: [Track Name]"
- Track appears as unlocked in the music list
- Total tracks: 600+ in OSRS
- Some tracks require quests or minigames
**Verification:**
- Track unlocked on first entry
- Correct track name
- Appears in music list
**ScapeAPI Equivalent:**
```
# Visit new area
# "Music track unlocked: [name]"
```

### TEST-3503: Music List Interface
**Category:** Interface
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** None
**Steps:**
1. Open music list interface
2. Browse unlocked and locked tracks
3. Click to manually play an unlocked track
**Expected Tick Data:**
- Music list shows all tracks
- Green: unlocked, Red: locked
- Can manually play any unlocked track
- Auto-play: plays area-appropriate track by default
- Loop: tracks loop until area change or manual change
**Verification:**
- Correct unlock status for each track
- Manual playback works
**ScapeAPI Equivalent:**
```
# Music list interface
# Unlocked tracks playable
```

### TEST-3504: Quest-Locked Music Tracks
**Category:** Unlocking
**ScapeAPI Command:** N/A
**Location:** Quest areas
**Requirements:** Quest completion
**Steps:**
1. Enter a quest-locked area (e.g., Prifddinas after SOTE)
2. Record new tracks unlocked
3. Verify tracks were locked before quest
**Expected Tick Data:**
- Some tracks only unlock during/after quests
- Area must be accessible (quest unlocks the area)
- Track unlocks when entering the area
- Multiple tracks may unlock in quest-only zones
**Verification:**
- Tracks locked before quest
- Unlocked on area entry after quest
**ScapeAPI Equivalent:**
```
# Enter quest area
# New tracks unlocked
```

### TEST-3505: Dungeon Music
**Category:** Area Music
**ScapeAPI Command:** N/A
**Location:** Various dungeons
**Requirements:** Access to dungeons
**Steps:**
1. Enter a dungeon (Lumbridge Swamp cave)
2. Record music track change to dungeon theme
3. Exit dungeon, record track change back
**Expected Tick Data:**
- Dungeons have their own music tracks
- Track changes on dungeon entry
- Track reverts on exit
- Different sections of large dungeons may have different tracks
**Verification:**
- Correct dungeon track plays
- Track changes on entry/exit
**ScapeAPI Equivalent:**
```
# Enter dungeon
# Dungeon music plays
# Exit: surface music resumes
```

### TEST-3506: Boss Music
**Category:** Boss Themes
**ScapeAPI Command:** N/A
**Location:** Boss encounters
**Requirements:** Boss access
**Steps:**
1. Enter a boss instance (Vorkath, Zulrah)
2. Record boss-specific music
3. Record track change when leaving
**Expected Tick Data:**
- Bosses have unique music tracks
- Track plays on instance entry
- Track reverts on instance exit or death
- Boss music adds tension/atmosphere
**Verification:**
- Correct boss track plays
- Reverts on exit
**ScapeAPI Equivalent:**
```
# Enter boss instance
# Boss theme plays
```

### TEST-3507: Music Cape Requirement
**Category:** Achievement
**ScapeAPI Command:** N/A
**Location:** Music tutor
**Requirements:** All music tracks unlocked
**Steps:**
1. Check total unlocked tracks
2. Compare with total available
3. When all unlocked: music cape purchasable
**Expected Tick Data:**
- Music cape requires ALL tracks unlocked
- 600+ tracks total
- Some tracks require high skill levels, quest completion, or rare events
- Cape is a cosmetic achievement item
**Verification:**
- All tracks required for cape
- Cape purchasable from music tutor
**ScapeAPI Equivalent:**
```
# All tracks unlocked
# Music cape available
```

### TEST-3508: Sound Effects Toggle
**Category:** Settings
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** None
**Steps:**
1. Toggle sound effects on/off
2. Perform actions (mining, combat, eating)
3. Verify sounds play or are muted
**Expected Tick Data:**
- Sound effects: separate from music
- Includes: combat hits, skill actions, UI clicks
- Volume adjustable separately from music
- Can be muted independently
**Verification:**
- Sound effects toggle works
- Volume adjustment works
**ScapeAPI Equivalent:**
```
# Sound effects controlled via settings
```

### TEST-3509: Ambient Sound
**Category:** Audio
**ScapeAPI Command:** N/A
**Location:** Various environments
**Requirements:** None
**Steps:**
1. Visit different biomes (forest, cave, shore)
2. Listen for ambient sounds
3. Record ambient audio changes
**Expected Tick Data:**
- Ambient sounds: wind, water, birds, cave drips
- Change with environment type
- Layer with music and sound effects
- Volume adjustable
**Verification:**
- Correct ambient for environment type
**ScapeAPI Equivalent:**
```
# Ambient audio changes with area
```

### TEST-3510: Login/Logout Music
**Category:** System Music
**ScapeAPI Command:** N/A
**Location:** Login screen
**Requirements:** None
**Steps:**
1. Start the client
2. Listen to login screen music
3. Log in and note transition to game music
**Expected Tick Data:**
- Login screen: "Scape Main" theme
- Game entry: transitions to area music
- Logout: returns to login music
**Verification:**
- Correct login theme
- Transition on login
**ScapeAPI Equivalent:**
```
# Login screen: Scape Main
# In-game: area-based music
```

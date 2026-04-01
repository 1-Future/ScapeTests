# Collection Log Tests

## Overview
The Collection Log tracks unique item drops from bosses, clue scrolls, minigames, and other sources. It shows which items have been obtained and total quantities. This file tests log source categories, completion tracking, and broadcast mechanics.

## Prerequisites
- Boss kills with unique drops
- Completed clue scrolls
- Minigame rewards obtained
- Various skilling activities

---

## Tests

### TEST-4301: Collection Log Entry on Unique Drop
**Category:** Tracking
**ScapeAPI Command:** `kc`
**Location:** Any boss
**Requirements:** Boss kill with unique drop
**Steps:**
1. Kill a boss and receive a unique drop
2. Open collection log
3. Verify the item is now marked as obtained
**Expected Tick Data:**
- Log updates on the tick the item is received
- Item icon changes from grayed-out to colored
- Quantity counter shows total received
- Chat message: "New item added to your collection log: [item name]"
- First obtain is highlighted differently
**Verification:**
- Item marked as obtained on receive tick
- Quantity counter accurate
- Chat notification on new entry
**ScapeAPI Equivalent:**
```
attack boss
# Unique drop received
kc boss
# Collection log updated
```

### TEST-4302: Collection Log Categories
**Category:** Organization
**ScapeAPI Command:** N/A
**Location:** Collection log interface
**Requirements:** None
**Steps:**
1. Open collection log
2. Browse categories: Bosses, Raids, Clues, Minigames, Other
3. Check subcategories within each
**Expected Tick Data:**
- Bosses: each boss has its own page
- Raids: Theatre of Blood, Chambers of Xeric, etc.
- Clues: Beginner, Easy, Medium, Hard, Elite, Master
- Minigames: Pest Control, Barb Assault, etc.
- Other: random events, skilling, etc.
- Each page shows all possible drops and which are obtained
**Verification:**
- All categories present
- All items listed per source
- Obtained/unobtained status correct
**ScapeAPI Equivalent:**
```
# Collection log interface
# Browse by category
# Each source shows all possible drops
```

### TEST-4303: Kill Count Display in Log
**Category:** KC Tracking
**ScapeAPI Command:** `kc`
**Location:** Collection log
**Requirements:** Boss kills
**Steps:**
1. Open collection log to a boss page
2. Check KC displayed
3. Kill the boss once more
4. Verify KC updates
**Expected Tick Data:**
- KC shown at the top of each boss page
- Updates after each kill
- KC is separate from the Slayer task counter
- KC persists forever (never resets)
**Verification:**
- KC increments by 1 per kill
- Matches chat message KC
**ScapeAPI Equivalent:**
```
kc vorkath
# Shows total Vorkath kills
# Matches collection log KC
```

### TEST-4304: Clue Scroll Log
**Category:** Clues
**ScapeAPI Command:** N/A
**Location:** Collection log
**Requirements:** Completed clue scrolls
**Steps:**
1. Complete a hard clue scroll
2. Open collection log, navigate to Hard Clues
3. Check completion count and unique items
**Expected Tick Data:**
- Shows total clues completed per tier
- All possible rewards listed
- Obtained items highlighted
- Completion count: total caskets opened
- Each tier has its own page
**Verification:**
- Completion count accurate
- Unique items tracked correctly
**ScapeAPI Equivalent:**
```
# Complete clue scroll
# Collection log: Hard Clues
# Completion count +1
# New uniques marked
```

### TEST-4305: Collection Log Broadcast
**Category:** Social
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** New collection log entry
**Steps:**
1. Receive a new collection log item
2. Observe broadcast message in chat
3. Check if nearby players see the broadcast
**Expected Tick Data:**
- New log entry: broadcast to friends/clan chat
- "Player has received a new collection log item: [item]"
- Broadcast settings: off, friends, clan, world
- Configurable in settings
- Includes KC when applicable
**Verification:**
- Broadcast appears on new entry
- Settings control visibility
**ScapeAPI Equivalent:**
```
# New collection log item
# Broadcast: "Player received [item] at KC [count]"
```

### TEST-4306: Duplicate Tracking
**Category:** Quantity
**ScapeAPI Command:** N/A
**Location:** Collection log
**Requirements:** Multiple of same unique drop
**Steps:**
1. Receive a second copy of a unique item
2. Open collection log
3. Verify quantity counter shows 2
**Expected Tick Data:**
- Quantity counter increments per duplicate
- Shows total received (not just first obtain)
- Example: "Tanzanite fang x3" means 3 received total
- No gameplay effect for duplicates (cosmetic tracking)
**Verification:**
- Counter increments per duplicate
- All duplicates tracked
**ScapeAPI Equivalent:**
```
# Receive duplicate unique
# Collection log: quantity +1
```

### TEST-4307: Minigame Rewards in Log
**Category:** Minigames
**ScapeAPI Command:** N/A
**Location:** Collection log
**Requirements:** Minigame reward items
**Steps:**
1. Obtain a reward from Pest Control (void equipment)
2. Check collection log minigames section
3. Verify item marked as obtained
**Expected Tick Data:**
- Minigame rewards tracked separately from boss drops
- Each minigame has its own page
- Shows all possible rewards
- Point purchases count as obtained
**Verification:**
- Minigame rewards tracked correctly
- Purchase counts as obtained
**ScapeAPI Equivalent:**
```
# Buy void equipment from Pest Control
# Collection log: Pest Control updated
```

### TEST-4308: Other/Miscellaneous Log Entries
**Category:** Other Sources
**ScapeAPI Command:** N/A
**Location:** Various
**Requirements:** Various activities
**Steps:**
1. Obtain items from skilling (e.g., pet from mining)
2. Obtain items from random events
3. Check "Other" section of collection log
**Expected Tick Data:**
- Skilling pets tracked under "Other"
- Random event rewards tracked
- Champion scrolls tracked
- Various miscellaneous drops tracked
- Each source has its own page
**Verification:**
- Miscellaneous items tracked correctly
- Sources properly categorized
**ScapeAPI Equivalent:**
```
# Skilling pet obtained
# Collection log: Other section updated
```

### TEST-4309: Collection Log Completion Percentage
**Category:** Completion
**ScapeAPI Command:** N/A
**Location:** Collection log
**Requirements:** Various obtained items
**Steps:**
1. Open collection log
2. Check overall completion percentage
3. Check per-category completion
**Expected Tick Data:**
- Overall: total obtained / total possible items
- Per category: obtained / possible within that category
- Per boss: obtained / possible for that specific boss
- Percentage updates in real time
- Some items are extremely rare (3rd age, pets)
**Verification:**
- Percentages calculate correctly
- Update on new obtains
**ScapeAPI Equivalent:**
```
# Collection log completion
# X / Y total items (Z%)
```

### TEST-4310: Collection Log Hiscores
**Category:** Competition
**ScapeAPI Command:** N/A
**Location:** Hiscores interface
**Requirements:** Collection log entries
**Steps:**
1. Check collection log hiscores
2. View ranking by total unique items
3. Compare with other players
**Expected Tick Data:**
- Hiscores track total unique collection log slots filled
- Ranking: most unique items = higher rank
- Does not count duplicates (only unique slots)
- Updated periodically
- Separate from regular skill hiscores
**Verification:**
- Ranking based on unique items
- Duplicates don't count
**ScapeAPI Equivalent:**
```
# Collection log hiscores
# Ranked by unique items obtained
```

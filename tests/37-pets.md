# Pet Tests

## Overview
Pets are rare cosmetic followers obtained from bosses, skilling, and other content. They follow the player and can be insured against loss. This file tests pet drop rates, following behavior, insurance, and pet management.

## Prerequisites
- Boss access for combat pets
- High skill levels for skilling pets
- 500,000 gp for pet insurance (Probita NPC)

---

## Tests

### TEST-3701: Boss Pet Drop
**Category:** Obtaining
**ScapeAPI Command:** `attack`, `kc`
**Location:** Any boss
**Requirements:** Boss access, many kills
**Steps:**
1. Kill a boss (e.g., Vorkath: 1/3,000 pet chance)
2. Record KC each kill
3. Eventually receive pet
**Expected Tick Data:**
- Pet drop: independent roll per kill
- "You have a funny feeling like you're being followed"
- Pet appears following the player
- If inventory/follower slot occupied: pet goes to inventory
- If both full: pet is lost
**Verification:**
- Drop rate matches known rate (statistical verification)
- Chat message on receive
- Pet follows immediately
**ScapeAPI Equivalent:**
```
attack vorkath
kc vorkath
# Pet roll: 1/3000 per kill
# "You have a funny feeling..."
```

### TEST-3702: Skilling Pet Drop
**Category:** Obtaining
**ScapeAPI Command:** `mine`, `chop`, `fish`
**Location:** Any skilling area
**Requirements:** High skill levels
**Steps:**
1. Perform skilling actions (mining, woodcutting, fishing)
2. Record actions per pet chance
3. Rate varies by skill and activity type
**Expected Tick Data:**
- Mining pet (Rock Golem): ~1/741,600 per action (base)
- Woodcutting pet (Beaver): ~1/317,600 per action (base)
- Fishing pet (Heron): ~1/636,000 per action (base)
- Higher level activities have better rates
- Same chat message as boss pets
**Verification:**
- Drop rate matches known values for the activity
- Higher tier activities have better rates
**ScapeAPI Equivalent:**
```
mine
# Very rare: ~1/741,600 per mining action for Rock Golem
```

### TEST-3703: Pet Following Behavior
**Category:** Following
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** A pet
**Steps:**
1. Call your pet (interact from inventory or pet list)
2. Walk around
3. Observe pet following behavior
**Expected Tick Data:**
- Pet follows 1 tile behind player
- Pet moves at walking speed (1 tile/tick)
- If player runs, pet teleports to keep up
- Pet cannot be attacked by other players
- Pet occupies a tile but does not block movement
**Verification:**
- Pet follows consistently
- Teleports when too far behind
- Cannot be attacked
**ScapeAPI Equivalent:**
```
# Call pet
# Pet follows player
# Teleports if too far
```

### TEST-3704: Pet Insurance
**Category:** Insurance
**ScapeAPI Command:** N/A
**Location:** Probita NPC (East Varrock)
**Requirements:** Pet, 500,000 gp
**Steps:**
1. Talk to Probita
2. Insure pet for 500,000 gp
3. Verify insurance status
**Expected Tick Data:**
- Insurance cost: 500,000 gp one-time per pet
- Insured pet: recoverable after death for 1,000,000 gp
- Uninsured pet: LOST FOREVER on death
- Insurance is permanent (pay once)
- Must reclaim from Probita after death
**Verification:**
- 500k insurance cost
- 1M reclaim cost
- Permanent insurance
**ScapeAPI Equivalent:**
```
# Insure pet for 500,000 gp
# If pet is lost: reclaim for 1,000,000 gp
```

### TEST-3705: Pet on Death (Insured)
**Category:** Death
**ScapeAPI Command:** `hp`
**Location:** Dangerous area
**Requirements:** Insured pet following
**Steps:**
1. Die with insured pet following
2. Pet disappears
3. Visit Probita
4. Pay 1,000,000 gp to reclaim
**Expected Tick Data:**
- Pet lost on dangerous death
- Probita holds the pet
- 1M gp reclaim fee
- Pet returned exactly as it was
**Verification:**
- Pet lost on death
- Recoverable from Probita
- 1M fee correct
**ScapeAPI Equivalent:**
```
# Die with insured pet
# Visit Probita
# Pay 1M to reclaim
```

### TEST-3706: Pet on Death (Uninsured)
**Category:** Death
**ScapeAPI Command:** `hp`
**Location:** Dangerous area
**Requirements:** Uninsured pet following
**Steps:**
1. Die with uninsured pet following
2. Pet is PERMANENTLY LOST
3. Must re-obtain from the original source
**Expected Tick Data:**
- Uninsured pet: lost forever on death
- No way to recover
- Must kill boss again or skill again for new drop
- "You have lost your pet"
**Verification:**
- Pet permanently lost
- No recovery possible
**ScapeAPI Equivalent:**
```
# Die with uninsured pet
# Pet is gone forever
```

### TEST-3707: Duplicate Pet Drop
**Category:** Duplicates
**ScapeAPI Command:** `attack`
**Location:** Boss where you already have the pet
**Requirements:** Already own the boss pet
**Steps:**
1. Kill the boss again after already having the pet
2. Get another pet drop
3. Record behavior
**Expected Tick Data:**
- "You have a funny feeling like you would have been followed..."
- Chat message indicates duplicate (different from first time)
- Pet is not added (already have it)
- Collection log records the duplicate
- Drop is essentially wasted
**Verification:**
- Duplicate message differs from first obtain
- No second pet given
- Collection log records it
**ScapeAPI Equivalent:**
```
attack boss
# "You have a funny feeling like you would have been followed..."
# Duplicate pet, already owned
```

### TEST-3708: Pet Menagerie (POH Storage)
**Category:** Storage
**ScapeAPI Command:** `house`
**Location:** Player-owned house
**Requirements:** POH with menagerie room
**Steps:**
1. Build a menagerie in POH (37 Construction)
2. Store a pet in the menagerie
3. Retrieve pet later
**Expected Tick Data:**
- Menagerie stores pets in the house
- Can store multiple pets
- Stored pets wander around the menagerie
- Can retrieve any stored pet
- Only one pet can follow at a time
**Verification:**
- Pet stored and retrievable
- Multiple pets storable
- Only one active follower
**ScapeAPI Equivalent:**
```
house
# Store pet in menagerie
# Retrieve later
```

### TEST-3709: Pet Transmog
**Category:** Customization
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** Boss pet with transmog variants
**Steps:**
1. Use a pet with transmog option
2. Apply a different variant
3. Verify appearance changes
**Expected Tick Data:**
- Some pets have variant appearances
- Metamorphosis option to switch between variants
- No cost to switch (usually)
- Example: Midnight/Noon for Grotesque Guardians pet
**Verification:**
- Variant appearance changes correctly
- Free to switch
**ScapeAPI Equivalent:**
```
# Transmog pet to different variant
# Appearance changes
```

### TEST-3710: Pet List and Collection
**Category:** Tracking
**ScapeAPI Command:** N/A
**Location:** Collection log interface
**Requirements:** Owned pets
**Steps:**
1. Open collection log
2. Navigate to pet section
3. Check which pets are obtained
**Expected Tick Data:**
- Collection log tracks all obtained pets
- Shows pet source (boss name, skill)
- Total pets available: 50+
- Each pet has an icon in the log
- Obtained pets are highlighted
**Verification:**
- Correct pets marked as obtained
- Unobtained pets shown as locked
**ScapeAPI Equivalent:**
```
# Collection log: pet section
# Shows obtained and missing pets
```

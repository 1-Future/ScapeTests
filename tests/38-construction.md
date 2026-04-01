# Construction Tests

## Overview
Construction allows building a player-owned house (POH) with rooms, furniture, portals, and functional features. This file tests room building, furniture crafting, hotspot mechanics, butler usage, and POH portal system.

## Prerequisites
- 50+ Construction recommended
- Planks (regular, oak, teak, mahogany)
- Saw, hammer, nails
- Coins for room costs and butler wages

---

## Tests

### TEST-3801: POH Entry
**Category:** House Access
**ScapeAPI Command:** `house`
**Location:** House portal (Rimmington, Yanille, etc.)
**Requirements:** 1+ Construction
**Steps:**
1. Use house portal
2. Select "Enter your house"
3. Record entry tick and loading
**Expected Tick Data:**
- House loads in 2-3 ticks
- Default house: single room (garden or parlour)
- Build mode vs normal mode selectable on entry
- Friends can visit if permission set
**Verification:**
- House loads correctly
- Default room present
- Mode selection works
**ScapeAPI Equivalent:**
```
house
# Enter POH
# Default room visible
```

### TEST-3802: Room Addition
**Category:** Building
**ScapeAPI Command:** `house`
**Location:** POH (build mode)
**Requirements:** Construction level for room, coins
**Steps:**
1. Enter build mode
2. Click a door hotspot
3. Select room type (e.g., kitchen: 5 Con, 5000 gp)
4. Choose rotation
5. Room built
**Expected Tick Data:**
- Room cost varies by type (5k-50k gp)
- Room appears instantly after payment
- Connected to existing room via door
- Max rooms scales with Construction level
- Can rotate before placing
**Verification:**
- Correct GP deducted
- Room placed in chosen direction
- Room limit enforced
**ScapeAPI Equivalent:**
```
house
# Build mode: add room
# Kitchen: 5000 gp
```

### TEST-3803: Furniture Building at Hotspot
**Category:** Building
**ScapeAPI Command:** `house`
**Location:** POH (build mode)
**Requirements:** Materials, level for furniture
**Steps:**
1. Click a furniture hotspot in build mode
2. Select furniture tier (e.g., oak larder: 33 Con, 8 oak planks)
3. Build furniture
4. Record materials consumed and XP
**Expected Tick Data:**
- Build action: 3-4 ticks
- Materials consumed from inventory
- XP granted on build (480 XP for oak larder)
- Saw + hammer required in inventory
- Higher tier = better stats/functionality + more XP
**Verification:**
- Materials consumed correctly
- XP matches expected amount
- Furniture appears in hotspot
**ScapeAPI Equivalent:**
```
house
# Build oak larder at hotspot
# 8 oak planks consumed
# 480 Construction XP
```

### TEST-3804: Furniture Removal (No Refund)
**Category:** Building
**ScapeAPI Command:** `house`
**Location:** POH (build mode)
**Requirements:** Existing furniture
**Steps:**
1. Right-click furniture in build mode
2. Select "Remove"
3. Furniture destroyed, hotspot empty
4. No materials returned
**Expected Tick Data:**
- Removal: instant (1 tick)
- No materials refunded
- Hotspot reverts to empty state
- Can build new furniture immediately
**Verification:**
- No material refund
- Hotspot empty after removal
**ScapeAPI Equivalent:**
```
house
# Remove furniture
# No materials returned
```

### TEST-3805: Portal Chamber Teleports
**Category:** Portals
**ScapeAPI Command:** `teleport`
**Location:** POH portal chamber
**Requirements:** 50+ Construction, portal frame built
**Steps:**
1. Build portal frame in portal chamber
2. Attune portal to destination (e.g., Varrock: runes required)
3. Use portal to teleport
**Expected Tick Data:**
- Portal frame: 50 Construction
- Attunement costs runes (same as the teleport spell)
- Once attuned: unlimited free teleports from POH
- Up to 3 portals per portal room
- Multiple portal rooms possible
**Verification:**
- Portal attuned with correct rune cost
- Unlimited free teleports after attunement
- Correct destination
**ScapeAPI Equivalent:**
```
house
# Use portal: teleport to Varrock
teleport varrock
pos
```

### TEST-3806: Butler Service (Un-noting Planks)
**Category:** Butler
**ScapeAPI Command:** `house`
**Location:** POH
**Requirements:** Demon butler (50 Con), noted planks
**Steps:**
1. Hire demon butler in POH
2. Give him noted planks
3. He un-notes them and returns to inventory
4. Record time for trip
**Expected Tick Data:**
- Demon butler: fastest butler, 10k gp hiring fee
- Un-notes up to 26 items per trip
- Trip time: ~7 ticks
- Costs 10k gp per ~8 trips (periodic payment)
- Significantly speeds up Construction training
**Verification:**
- 26 items per trip
- ~7 tick trip time
- Periodic payment required
**ScapeAPI Equivalent:**
```
house
# Butler un-notes 26 planks
# ~7 ticks per trip
```

### TEST-3807: Gilded Altar Prayer Training
**Category:** Prayer Training
**ScapeAPI Command:** `bury`
**Location:** POH with gilded altar
**Requirements:** Gilded altar, 2 incense burners, bones
**Steps:**
1. Light both incense burners (marrentill + tinderbox)
2. Use bones on gilded altar
3. Record XP per bone
**Expected Tick Data:**
- Gilded altar + 2 burners: 350% base XP
- Dragon bone: 72 * 3.5 = 252 XP per bone
- Superior dragon bone: 150 * 3.5 = 525 XP
- ~4 ticks per bone offered
- Burners stay lit for ~2 minutes each
**Verification:**
- XP is exactly 350% of base bury value
- Burners must be lit for full bonus
**ScapeAPI Equivalent:**
```
house
# Use bones on gilded altar
# 252 XP per dragon bone (350% of 72)
```

### TEST-3808: Jewellery Box Teleports
**Category:** Furniture Features
**ScapeAPI Command:** `teleport`
**Location:** POH with jewellery box
**Requirements:** 91 Construction for ornate jewellery box
**Steps:**
1. Build ornate jewellery box
2. Use it for various teleports
3. Record destinations available
**Expected Tick Data:**
- Ornate jewellery box: all jewellery teleport destinations
- Includes: ring of dueling, games necklace, combat bracelet, etc.
- Free unlimited teleports (no charges needed)
- Interface shows all destinations
**Verification:**
- All jewellery destinations available
- No charges consumed
- Free unlimited use
**ScapeAPI Equivalent:**
```
house
# Use jewellery box
# Teleport to any jewellery destination for free
```

### TEST-3809: POH Visitor System
**Category:** Social
**ScapeAPI Command:** `house`
**Location:** House portal
**Requirements:** Another player, house permission set
**Steps:**
1. Set house to "Anyone" or "Friends"
2. Another player uses portal and enters your house
3. Visitor can use your portals, altars, pools
**Expected Tick Data:**
- Visitor permission: Anyone, Friends, Clan, Locked
- Visitors can use: portals, altars, pools, storage
- Visitors cannot modify the house
- Multiple visitors allowed simultaneously
- House stays loaded while owner or visitors are inside
**Verification:**
- Permission system works correctly
- Visitors can use functional furniture
- Cannot modify house as visitor
**ScapeAPI Equivalent:**
```
house
# Set permission to "Anyone"
# Other players can visit and use features
```

### TEST-3810: Restoration Pool
**Category:** Furniture Features
**ScapeAPI Command:** `hp`, `skills`
**Location:** POH with ornate rejuvenation pool
**Requirements:** 90 Construction
**Steps:**
1. Build ornate rejuvenation pool
2. Use pool with reduced HP/prayer/stats
3. Record restoration
**Expected Tick Data:**
- Ornate pool: restores HP, prayer, run energy, special attack, and all stats
- Full restoration in 1 tick
- Cures poison and venom
- Unlimited uses
- Most valuable POH feature
**Verification:**
- All resources fully restored
- Poison/venom cured
- 1-tick restoration
**ScapeAPI Equivalent:**
```
house
# Use ornate pool
hp
# Full HP
skills
# All stats restored
energy
# 100% energy
```

### TEST-3811: Room Removal
**Category:** Building
**ScapeAPI Command:** `house`
**Location:** POH (build mode)
**Requirements:** Room to remove
**Steps:**
1. Enter build mode
2. Right-click room, select "Remove"
3. Confirmation dialog
4. Room and all furniture destroyed
**Expected Tick Data:**
- Room removal: requires all furniture removed first
- Or confirm to destroy room with furniture
- No material refund for furniture
- GP not refunded for room cost
- Cannot remove if it disconnects other rooms
**Verification:**
- Furniture destroyed (no refund)
- Room cost not refunded
- Cannot create disconnected rooms
**ScapeAPI Equivalent:**
```
house
# Remove room
# All furniture inside destroyed
# No refunds
```

### TEST-3812: Mahogany Homes XP Rate
**Category:** Training Method
**ScapeAPI Command:** N/A
**Location:** Mahogany Homes NPC
**Requirements:** 30+ Construction, planks, steel bars
**Steps:**
1. Get a contract from Amy
2. Travel to assigned house
3. Repair furniture items
4. Return for reward
**Expected Tick Data:**
- XP reward based on contract tier and Construction level
- Beginner (1-19): lower XP, fewer repairs
- Expert (70+): higher XP, more repairs
- Points earned for Carpenter's outfit
- Higher XP/plank efficiency than regular training
**Verification:**
- XP and points match tier
- Material consumption correct
- Higher efficiency than POH training
**ScapeAPI Equivalent:**
```
# Mahogany Homes contract
# Repair furniture
# Return for XP + points
```

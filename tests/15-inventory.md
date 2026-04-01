# Inventory Tests

## Overview
The OSRS inventory has 28 slots. Items can stack (coins, runes, arrows) or occupy individual slots. Weight affects run energy. This file tests item pickup, dropping, stacking rules, noted items, and weight calculations.

## Prerequisites
- Various items: stackable (coins, runes), non-stackable (food, equipment)
- Noted items from bank
- Heavy items for weight testing

---

## Tests

### TEST-1501: Inventory Capacity (28 Slots)
**Category:** Capacity
**ScapeAPI Command:** `inventory`
**Location:** Any area
**Requirements:** 28+ items

**Steps:**
1. Fill all 28 inventory slots
2. Attempt to pick up another item
3. Record what happens

**Expected Tick Data:**
- Inventory holds exactly 28 slots
- When full, pickup fails: "Your inventory is too full to hold any more"
- Cannot pick up non-stackable items when full
- CAN pick up stackable items if that stack already exists in inventory

**Verification:**
- 28-slot limit is absolute for non-stackable items
- Stackable items bypass the limit if stack exists
- Message appears on failed pickup attempt

**ScapeAPI Equivalent:**
```
inventory
# Shows 28/28 slots used
pickup item
# "Inventory is full" if no stacking possible
```

---

### TEST-1502: Item Stacking (Coins, Runes)
**Category:** Stacking
**ScapeAPI Command:** `inventory`
**Location:** Any area
**Requirements:** Coins, runes, arrows

**Steps:**
1. Have 100 coins in one slot
2. Pick up 50 more coins
3. Verify they stack to 150 in the same slot
4. Check that only 1 inventory slot is used

**Expected Tick Data:**
- Stackable items: coins, runes, arrows, bolts, darts
- Stack limit: 2,147,483,647 (max 32-bit signed integer)
- Picking up stackable items adds to existing stack
- Does not consume a new inventory slot
- Stack quantity displayed on the item

**Verification:**
- Coins stack in a single slot
- Quantity increases correctly
- No additional slot consumed

**ScapeAPI Equivalent:**
```
inventory
# Shows: Coins x 100
pickup coins
inventory
# Shows: Coins x 150
```

---

### TEST-1503: Non-Stackable Items
**Category:** Stacking
**ScapeAPI Command:** `inventory`
**Location:** Any area
**Requirements:** Multiple of the same non-stackable item (e.g., lobsters)

**Steps:**
1. Have 5 lobsters in inventory
2. Verify each takes its own slot (5 slots used)
3. Pick up another lobster (6th slot used)

**Expected Tick Data:**
- Non-stackable items: food, equipment, potions, most objects
- Each item occupies exactly 1 slot
- Same item type can fill multiple slots
- 28 lobsters = 28 slots = full inventory

**Verification:**
- Each non-stackable item uses 1 slot
- Cannot hold more than 28 non-stackable items

**ScapeAPI Equivalent:**
```
inventory
# 5 lobsters, each in separate slot
# 5 slots used
```

---

### TEST-1504: Item Drop and Ground Appearance
**Category:** Drop Mechanics
**ScapeAPI Command:** `drop`
**Location:** Any area
**Requirements:** Any item

**Steps:**
1. Drop an item
2. Record the tick it appears on the ground
3. Record visibility: initially only you can see it
4. Wait for it to become visible to others
5. Wait for despawn

**Expected Tick Data:**
- Item appears on ground instantly on drop tick (1 tick)
- Visible only to dropper for 100 ticks (60 seconds)
- Then visible to all players for 100 ticks (60 seconds)
- Then despawns after another 100 ticks
- Total ground time: ~300 ticks (3 minutes)
- Tradeable items follow this cycle; untradeables may differ

**Verification:**
- Drop is instant (1 tick)
- Visibility phases match timing
- Despawn after total 300 ticks

**ScapeAPI Equivalent:**
```
drop lobster
# Item on ground at player position
# Visible to player for 60 seconds
# Then visible to all for 60 seconds
# Then despawns
```

---

### TEST-1505: Item Pickup Timing
**Category:** Pickup
**ScapeAPI Command:** `pickup`
**Location:** Any area with ground items
**Requirements:** Items on the ground, free inventory space

**Steps:**
1. Drop an item
2. Pick it up
3. Record the tick delay for pickup

**Expected Tick Data:**
- Pickup action: 1 tick
- Item appears in first available inventory slot
- If stackable and stack exists: adds to stack
- Player must be on the same tile or adjacent tile
- Walking to item tile first if not adjacent

**Verification:**
- Pickup is instant (1 tick once adjacent)
- Correct inventory slot placement
- Stack behavior correct

**ScapeAPI Equivalent:**
```
drop coins
pickup coins
inventory
# Coins back in inventory
```

---

### TEST-1506: Noted Items
**Category:** Notes
**ScapeAPI Command:** `inventory`
**Location:** Bank area
**Requirements:** Bank access, items to note

**Steps:**
1. Deposit 100 lobsters into bank
2. Withdraw as noted
3. Check inventory: 100 noted lobsters in 1 slot

**Expected Tick Data:**
- Noted items stack like coins (single slot, quantity number)
- Noted items cannot be consumed (cannot eat noted lobster)
- Noted items can be traded and sold on GE
- Un-noting requires a bank or general store
- Noted lobster has a certificate-style appearance

**Verification:**
- Noted items occupy 1 slot regardless of quantity
- Cannot use/consume noted items
- Must un-note at bank to use

**ScapeAPI Equivalent:**
```
withdraw 100 lobster noted
inventory
# Shows: Lobster (noted) x 100 in 1 slot
```

---

### TEST-1507: Weight Calculation
**Category:** Weight
**ScapeAPI Command:** `inventory` (weight display)
**Location:** Any area
**Requirements:** Items with known weights

**Steps:**
1. Empty inventory, record weight (0 kg + equipment weight)
2. Pick up items with known weights
3. Record total weight change

**Expected Tick Data:**
- Weight = sum of all carried and equipped items
- Coins: 0 kg (weightless)
- Bronze bar: 1.8 kg
- Iron platebody: 9.0 kg
- Most stackable items: 0 kg
- Noted items: 0 kg (weightless)
- Minimum effective weight: 0 kg (negative does not help below 0 for drain)

**Verification:**
- Total weight matches sum of individual item weights
- Equipment weight included
- Negative weight from Graceful counts (but drain floors at 0)

**ScapeAPI Equivalent:**
```
inventory
# Weight displayed
# Sum of all item and equipment weights
```

---

### TEST-1508: Shift-Click Drop
**Category:** Quick Drop
**ScapeAPI Command:** `drop`
**Location:** Any area
**Requirements:** Items to drop, shift-click enabled

**Steps:**
1. Enable shift-click drop in settings
2. Hold shift and click an inventory item
3. Record drop timing

**Expected Tick Data:**
- Shift-click drop: instant 1-tick drop without right-click menu
- Can drop items rapidly (1 per tick)
- Full inventory of 28 items: droppable in 28 ticks (16.8 seconds)
- Some items are protected from shift-click (e.g., untradeables show a warning)

**Verification:**
- 1 tick per drop with shift-click
- Much faster than right-click -> drop (which takes extra ticks for menu)
- Some items require confirmation

**ScapeAPI Equivalent:**
```
drop lobster
# 1 tick
drop lobster
# 1 tick
# Repeat for all items
```

---

### TEST-1509: Destroy vs Drop (Untradeable Items)
**Category:** Item Removal
**ScapeAPI Command:** `drop`
**Location:** Any area
**Requirements:** An untradeable item (e.g., defender, fire cape)

**Steps:**
1. Right-click an untradeable item
2. Observe "Destroy" option instead of "Drop"
3. Select Destroy
4. Record confirmation dialog

**Expected Tick Data:**
- Untradeable items show "Destroy" instead of "Drop"
- Confirmation dialog: "Are you sure you want to destroy this item?"
- On confirm: item is permanently deleted (does not appear on ground)
- No ground item is created
- Item is gone forever (must re-obtain)

**Verification:**
- Untradeables are destroyed, not dropped
- Confirmation required
- Item does not appear on ground

**ScapeAPI Equivalent:**
```
drop fire cape
# Confirmation: "Destroy this item?"
# Item permanently deleted
```

---

### TEST-1510: Item Equip from Inventory
**Category:** Equipment Interaction
**ScapeAPI Command:** `equip`
**Location:** Any area
**Requirements:** Equippable item in inventory

**Steps:**
1. Have a rune scimitar in inventory
2. Click to equip it
3. Record inventory change and equipment change

**Expected Tick Data:**
- Equip is instant (1 tick)
- Item moves from inventory to equipment slot
- If equipment slot was occupied: old item moves to inventory
- If inventory is full and slot occupied: cannot equip
- Equipment bonuses apply immediately

**Verification:**
- Equip and unequip are each 1 tick
- Item swap between inventory and equipment is atomic
- Bonuses apply on the equip tick

**ScapeAPI Equivalent:**
```
equip rune scimitar
equipment
inventory
# Scimitar in weapon slot, previous weapon in inventory
```

---

### TEST-1511: Use Item on Item
**Category:** Item Interaction
**ScapeAPI Command:** Various crafting commands
**Location:** Any area
**Requirements:** Two items that combine (e.g., knife + log)

**Steps:**
1. Use knife on a log
2. Select product from the crafting interface
3. Record materials consumed and product created

**Expected Tick Data:**
- "Use Item on Item" triggers a crafting interface
- Interface shows available products based on materials and level
- Selection starts the crafting action
- Materials consumed on completion tick
- Product appears in inventory

**Verification:**
- Correct interface appears for valid item combinations
- Invalid combinations: "Nothing interesting happens"
- Materials consumed only on successful craft

**ScapeAPI Equivalent:**
```
# Use knife on log
fletch maple longbow (u)
inventory
# Log consumed, unstrung bow produced
```

---

### TEST-1512: Item Examine and Value
**Category:** Item Info
**ScapeAPI Command:** `inventory`
**Location:** Any area
**Requirements:** Various items

**Steps:**
1. Right-click and examine various items
2. Record examine text
3. Note alch values and GE prices

**Expected Tick Data:**
- Every item has examine text
- High alch value: approximately 60% of shop price
- Low alch value: approximately 40% of shop price
- GE value: determined by market (player-set)
- Examine action takes 0 ticks (instant, client-side)

**Verification:**
- Examine text matches wiki data
- Alch values match expected calculations
- GE prices are dynamic (market-driven)

**ScapeAPI Equivalent:**
```
inventory
# Shows items with names
# Alch values and GE prices accessible
```

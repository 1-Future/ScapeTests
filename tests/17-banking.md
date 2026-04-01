# Banking Tests

## Overview
Banks provide persistent storage with configurable capacity, tabs, placeholders, and presets. Banking interactions follow specific tick timing rules. This file tests deposit/withdraw mechanics, bank tabs, noted items, and preset loadouts.

## Prerequisites
- Bank access (any bank booth or chest)
- Items to deposit and withdraw
- Bank PIN set up (optional, for PIN tests)

---

## Tests

### TEST-1701: Deposit Single Item
**Category:** Deposit
**ScapeAPI Command:** `deposit`
**Location:** Any bank
**Requirements:** Items in inventory

**Steps:**
1. Open bank interface
2. Click an item to deposit 1
3. Record the tick of deposit and inventory change

**Expected Tick Data:**
- Deposit is instant (1 tick)
- Item disappears from inventory on deposit tick
- Item appears in bank on same tick
- Bank count for that item increases by deposited amount
- If item already in bank: quantity increases

**Verification:**
- 1-tick deposit
- Item count updates correctly in bank
- Inventory slot freed on deposit

**ScapeAPI Equivalent:**
```
deposit lobster
inventory
# Lobster removed from inventory
bank
# Lobster in bank
```

---

### TEST-1702: Withdraw Item
**Category:** Withdraw
**ScapeAPI Command:** `withdraw`
**Location:** Any bank
**Requirements:** Items in bank, free inventory space

**Steps:**
1. Open bank
2. Click an item to withdraw 1
3. Record the tick and inventory change

**Expected Tick Data:**
- Withdraw is instant (1 tick)
- Item appears in inventory on withdraw tick
- Bank count decreases by withdrawn amount
- If stack, specific quantity withdrawn (1, 5, 10, X, All)
- If inventory full: "Your inventory is too full"

**Verification:**
- 1-tick withdraw
- Correct quantity transferred
- Cannot withdraw to full inventory (non-stackable)

**ScapeAPI Equivalent:**
```
withdraw lobster
inventory
# Lobster in inventory
bank
# Lobster count decreased in bank
```

---

### TEST-1703: Deposit All Button
**Category:** Deposit
**ScapeAPI Command:** `deposit all`
**Location:** Any bank
**Requirements:** Multiple items in inventory

**Steps:**
1. Fill inventory with various items
2. Click "Deposit All" button
3. Record timing and result

**Expected Tick Data:**
- All 28 slots deposited in 1 tick
- Every item moved to bank simultaneously
- Equipment is NOT deposited (only inventory)
- Stackable items merge with existing bank stacks
- Empty inventory after deposit

**Verification:**
- Single tick deposits everything
- Equipment untouched
- All items correctly banked

**ScapeAPI Equivalent:**
```
deposit all
inventory
# Empty inventory
```

---

### TEST-1704: Bank Tabs
**Category:** Organization
**ScapeAPI Command:** `bank`
**Location:** Any bank
**Requirements:** Items in bank

**Steps:**
1. Create a new bank tab by dragging an item to a tab header
2. Move items between tabs
3. Record tab behavior

**Expected Tick Data:**
- Up to 9 tabs (1 main + 8 custom)
- Items in tabs are separate from main tab
- Tabs can be named (via RuneLite)
- Moving items between tabs is instant
- Withdrawing from a tab works the same as main bank

**Verification:**
- Tab system organizes items visually
- Items retain their properties regardless of tab
- Tab order can be rearranged

**ScapeAPI Equivalent:**
```
bank
# Shows items organized by tabs
withdraw lobster
# Works from any tab
```

---

### TEST-1705: Bank Placeholder Toggle
**Category:** Placeholders
**ScapeAPI Command:** `bank`
**Location:** Any bank
**Requirements:** Items in bank, placeholder mode enabled

**Steps:**
1. Enable placeholder mode in bank settings
2. Withdraw all of an item
3. Check if a placeholder remains in the bank slot

**Expected Tick Data:**
- With placeholders ON: empty slot shows grayed-out item icon
- Placeholder reserves the position for that item
- Re-depositing fills the placeholder slot
- Placeholders can be released (removed)
- Without placeholders: slot becomes empty when last item withdrawn

**Verification:**
- Placeholder appears when last item withdrawn
- Re-deposit goes to the placeholder slot
- Releasing placeholder frees the slot

**ScapeAPI Equivalent:**
```
# With placeholders on:
withdraw all lobster
bank
# Grayed-out lobster placeholder remains
deposit lobster
# Goes back to the placeholder slot
```

---

### TEST-1706: Withdraw as Noted
**Category:** Note Mode
**ScapeAPI Command:** `withdraw noted`
**Location:** Any bank
**Requirements:** Non-stackable items in bank

**Steps:**
1. Switch bank to "Note" withdraw mode
2. Withdraw 100 lobsters
3. Check inventory

**Expected Tick Data:**
- Noted items stack in a single inventory slot
- Noted lobster: same item but certificate form
- Cannot eat/use noted items
- Can sell noted items on GE
- Can un-note at a bank by depositing then withdrawing as item

**Verification:**
- 100 noted lobsters in 1 inventory slot
- Cannot consume noted food
- Can be traded and sold

**ScapeAPI Equivalent:**
```
withdraw 100 lobster noted
inventory
# Lobster (noted) x 100 in 1 slot
```

---

### TEST-1707: Bank PIN Entry
**Category:** Security
**ScapeAPI Command:** N/A
**Location:** Any bank
**Requirements:** Bank PIN set

**Steps:**
1. Set a 4-digit bank PIN
2. Log out and back in
3. Open bank
4. Enter PIN
5. Record tick timing of entry

**Expected Tick Data:**
- PIN dialog appears on first bank access per session
- 4-digit PIN entry via interface
- Correct PIN: bank opens normally
- Incorrect PIN: 3 attempts before lockout
- Lockout: cannot access bank for a period
- PIN protects bank, GE, POH, and other secure containers

**Verification:**
- PIN required once per session
- Correct PIN grants access
- Wrong PIN has attempt limit

**ScapeAPI Equivalent:**
```
bank
# PIN dialog appears
# Enter correct PIN
# Bank access granted
```

---

### TEST-1708: Bank Preset/Loadout System
**Category:** Presets
**ScapeAPI Command:** `bank`
**Location:** Any bank
**Requirements:** Saved preset

**Steps:**
1. Set up a specific gear and inventory loadout
2. Save it as a preset
3. Bank everything
4. Load the preset
5. Verify inventory and equipment match the saved configuration

**Expected Tick Data:**
- Preset load: deposits current inventory, then withdraws saved items
- Happens in 1-2 ticks (effectively instant)
- Can save equipment and inventory together
- Multiple presets can be saved
- Preset fails if items are missing from bank

**Verification:**
- Preset load correctly restores saved configuration
- Missing items: partial load with message
- Equipment and inventory both restored

**ScapeAPI Equivalent:**
```
bank
# Load preset 1
inventory
equipment
# Should match saved preset
```

---

### TEST-1709: Bank Capacity
**Category:** Capacity
**ScapeAPI Command:** `bank`
**Location:** Any bank
**Requirements:** Many different items

**Steps:**
1. Check current bank capacity (816 base slots)
2. Fill bank to near capacity
3. Attempt to deposit a new unique item at max capacity

**Expected Tick Data:**
- Base capacity: 816 unique item slots
- Bonus from authenticator and bank PIN: +40 slots
- Each unique item uses 1 slot regardless of stack quantity
- At max capacity: cannot deposit new unique items
- Can still deposit to existing stacks

**Verification:**
- Capacity limit enforced
- Stack quantities don't affect slot count
- Bonus slots from security features

**ScapeAPI Equivalent:**
```
bank
# Shows X/816 slots used
# At max: cannot deposit new unique items
```

---

### TEST-1710: Bank Value Display
**Category:** Information
**ScapeAPI Command:** `bank`
**Location:** Any bank
**Requirements:** Items with known values

**Steps:**
1. Deposit items with known GE values
2. Check bank value display
3. Compare with manually calculated total

**Expected Tick Data:**
- Bank value = sum of (quantity * GE price) for all items
- Updates as items are deposited/withdrawn
- Uses GE guide price (not alch value)
- Includes all tabs
- Can toggle between GE price and alch value display

**Verification:**
- Total bank value matches manual calculation
- Uses GE prices by default
- Updates in real time

**ScapeAPI Equivalent:**
```
bank
# Total value: X gp
# Sum of all items * GE price
```

---

### TEST-1711: Bank Distance Requirement
**Category:** Access
**ScapeAPI Command:** `bank`
**Location:** Near any bank
**Requirements:** None

**Steps:**
1. Stand 5 tiles from a bank booth
2. Attempt to bank
3. Observe player walks to booth then bank opens

**Expected Tick Data:**
- Must be adjacent (1 tile) to bank booth
- Player auto-walks to booth if farther
- Bank opens on the tick player reaches adjacency
- Cannot bank from a distance

**Verification:**
- Auto-walk to booth
- Bank opens when adjacent

**ScapeAPI Equivalent:**
```
bank
# Player walks to nearest bank booth
# Bank opens on arrival
```

---

### TEST-1712: Deposit Box
**Category:** Deposit
**ScapeAPI Command:** `deposit`
**Location:** Deposit box locations
**Requirements:** Items in inventory

**Steps:**
1. Find a deposit box (e.g., Port Sarim)
2. Use deposit box
3. Deposit items
4. Verify cannot withdraw

**Expected Tick Data:**
- Deposit box: deposit only (no withdrawal)
- Useful for quickly banking items in remote areas
- Same deposit mechanics as regular bank
- Cannot view bank contents
- Cannot withdraw or organize

**Verification:**
- Deposit works correctly
- No withdraw function
- Faster than finding full bank

**ScapeAPI Equivalent:**
```
deposit lobster
# Item banked via deposit box
# Cannot withdraw from deposit box
```

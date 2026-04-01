# Account Mode Tests

## Overview
OSRS has several account modes that restrict gameplay for added challenge: Ironman, Hardcore Ironman, Ultimate Ironman, and Group Ironman. This file tests mode-specific restrictions, trade limitations, and special death mechanics.

## Prerequisites
- Access to accounts of different modes (or knowledge of restrictions)
- No specific stats required

---

## Tests

### TEST-4001: Ironman Trade Restriction
**Category:** Ironman
**ScapeAPI Command:** `trade`
**Location:** Any area
**Requirements:** Ironman account
**Steps:**
1. On Ironman account, try to trade with another player
2. Record error message
3. Try to buy from GE
**Expected Tick Data:**
- Cannot trade with other players
- Cannot use Grand Exchange
- Cannot pick up items dropped by other players
- Must obtain all items yourself (drops, shops, skilling)
- "You are an Ironman, you stand alone"
**Verification:**
- Trade blocked
- GE blocked
- Item pickup from others blocked
**ScapeAPI Equivalent:**
```
trade player
# Error: Ironman cannot trade
ge buy lobster
# Error: Ironman cannot use GE
```

### TEST-4002: Ironman Shop Isolation
**Category:** Ironman
**ScapeAPI Command:** `shop`
**Location:** Any shop
**Requirements:** Ironman account
**Steps:**
1. Check shop stock on Ironman
2. Have a normal player buy from same shop
3. Verify Ironman stock unchanged
**Expected Tick Data:**
- Ironman has separate shop stock
- Other players' purchases don't affect Ironman stock
- Cannot buy items other players sold to shops
- Default stock only
**Verification:**
- Isolated shop stock
- Cannot buy player-sold items
**ScapeAPI Equivalent:**
```
shop
# Ironman sees isolated stock
# Unaffected by other players
```

### TEST-4003: Hardcore Ironman Death Consequences
**Category:** HCIM
**ScapeAPI Command:** N/A
**Location:** Dangerous area
**Requirements:** HCIM account
**Steps:**
1. Die on HCIM account in a dangerous area
2. Record status change: HCIM -> regular Ironman
3. Verify hiscores frozen
**Expected Tick Data:**
- First dangerous death: HCIM status permanently removed
- Becomes regular Ironman
- HCIM hiscores: frozen at death stats
- Cannot regain HCIM status
- Safe deaths do NOT affect HCIM status
**Verification:**
- Status change permanent
- Hiscores frozen
- Safe deaths are truly safe
**ScapeAPI Equivalent:**
```
# HCIM dies in dangerous area
# Status: HCIM -> regular Ironman
# Cannot recover HCIM
```

### TEST-4004: Ultimate Ironman No Bank
**Category:** UIM
**ScapeAPI Command:** `bank`
**Location:** Any bank
**Requirements:** UIM account
**Steps:**
1. Try to use a bank on UIM
2. Record error/restriction
3. Check item management alternatives
**Expected Tick Data:**
- UIM cannot use banks
- All items must be carried or stored in alternatives
- Looting bag: stores 28 items (wilderness only to fill)
- Death storage: die to store items at Death's office
- STASH units: store clue scroll equipment
**Verification:**
- Bank access denied
- Must use alternative storage methods
**ScapeAPI Equivalent:**
```
bank
# Error: Ultimate Ironman cannot use banks
```

### TEST-4005: Group Ironman Shared Features
**Category:** GIM
**ScapeAPI Command:** N/A
**Location:** Group storage
**Requirements:** GIM account
**Steps:**
1. Access group shared storage
2. Deposit items
3. Group member withdraws items
**Expected Tick Data:**
- Group of 2-5 Ironman players
- Shared storage chest
- Can trade within group
- Cannot trade outside group
- Shared collection log
- Group prestige system
**Verification:**
- Intra-group trading works
- External trading blocked
- Shared storage functional
**ScapeAPI Equivalent:**
```
# Group Ironman shared storage
deposit lobster
# Group member can withdraw
```

### TEST-4006: Ironman PvP Restrictions
**Category:** Ironman PvP
**ScapeAPI Command:** `attack`
**Location:** Wilderness
**Requirements:** Ironman account
**Steps:**
1. Enter wilderness on Ironman
2. Try to attack another player
3. Record restriction
**Expected Tick Data:**
- Ironman CAN enter wilderness
- Ironman CAN be attacked by others
- Ironman CANNOT attack other players first
- If killed: no items go to the killer (to prevent boosting)
- Ironman drops disappear (cannot be looted)
**Verification:**
- Cannot initiate PvP
- Can be attacked
- Items disappear on death (no transfer)
**ScapeAPI Equivalent:**
```
# Ironman cannot attack players
# Can be attacked by others
# Items disappear on death
```

### TEST-4007: Account Mode Selection
**Category:** Account Setup
**ScapeAPI Command:** N/A
**Location:** Tutorial Island / account creation
**Requirements:** New account
**Steps:**
1. Create new account
2. On Tutorial Island, talk to Iron Man tutor
3. Select account mode
4. Confirm selection
**Expected Tick Data:**
- Modes: Regular, Ironman, Hardcore Ironman, Ultimate Ironman
- Selection is permanent (cannot change back to regular)
- Can downgrade: HCIM -> Ironman (on death) or UIM -> Ironman (by choice)
- Cannot upgrade: regular cannot become Ironman
**Verification:**
- Mode selection on Tutorial Island
- Permanent choice
- Downgrade possible, upgrade not
**ScapeAPI Equivalent:**
```
# Account mode selected on creation
# Permanent (with downgrade options)
```

### TEST-4008: Ironman Collection Log
**Category:** Tracking
**ScapeAPI Command:** N/A
**Location:** Collection log interface
**Requirements:** Ironman account
**Steps:**
1. Open collection log
2. Verify all drops tracked
3. Compare with hiscores
**Expected Tick Data:**
- Collection log works same for all account types
- Ironman log is personal (not shared)
- GIM has shared collection log option
- All drops, pets, and uniques tracked
**Verification:**
- Log tracks all obtainable items
- Works same as regular accounts
**ScapeAPI Equivalent:**
```
# Collection log functions normally for Ironman
```

### TEST-4009: De-Ironing (Removing Ironman Status)
**Category:** Account Mode Change
**ScapeAPI Command:** N/A
**Location:** Account settings
**Requirements:** Ironman account
**Steps:**
1. Talk to Iron Man tutor
2. Request to remove Ironman status
3. Wait 7-day cooldown
4. Confirm removal
**Expected Tick Data:**
- De-ironing: removes Ironman restrictions
- 7-day waiting period (safety measure)
- Becomes a regular account permanently
- Cannot re-enable Ironman
- All items and stats kept
**Verification:**
- 7-day cooldown enforced
- Permanent removal
- Items and stats retained
**ScapeAPI Equivalent:**
```
# De-iron: remove Ironman status
# 7-day cooldown
# Becomes regular account permanently
```

### TEST-4010: Ironman Drop Table Behavior
**Category:** Drops
**ScapeAPI Command:** `attack`
**Location:** Any monster
**Requirements:** Ironman account
**Steps:**
1. Kill a monster on Ironman
2. Verify full drop table access
3. Record drops received
**Expected Tick Data:**
- Ironman has full access to all drop tables
- Same drop rates as regular accounts
- Must kill monster yourself (cannot have others damage it)
- If another player dealt ANY damage: no drops for Ironman
- Instanced bosses: always solo loot
**Verification:**
- Full drop table access when solo
- No drops if another player damaged the monster
**ScapeAPI Equivalent:**
```
attack monster
# Solo kill: full drop table access
# If another player helped: no drops for Ironman
```

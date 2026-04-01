# Death Mechanics Tests

## Overview
Death in OSRS has different consequences depending on location and account type. Items may be kept, lost, or sent to a gravestone. This file tests item retention rules, gravestone timers, death costs, and account-mode-specific death behavior.

## Prerequisites
- Expendable items for testing dangerous deaths
- Access to safe death locations (minigames)
- Knowledge of item values (GE and alch)
- Optional: Hardcore Ironman account for HCIM tests

---

## Tests

### TEST-2601: Items Kept on Death (Unskulled)
**Category:** Item Loss
**ScapeAPI Command:** `hp` (die)
**Location:** Any dangerous area
**Requirements:** 4+ items of known value

**Steps:**
1. Equip/carry items of varying value
2. Die to a monster
3. Check which items were kept (3 most valuable)

**Expected Tick Data:**
- Unskulled: keep 3 most valuable items
- Value determined by GE price (or alch value for untradeables)
- Items sorted by value, top 3 kept
- Remaining items go to gravestone or ground
- With Protect Item prayer active: keep 4

**Verification:**
- Exactly 3 items kept (4 with Protect Item)
- Kept items are the highest value ones
- All other items at grave/Death's office

**ScapeAPI Equivalent:**
```
# Die with 5 items
# Keep 3 most valuable
# 2 items at gravestone
```

---

### TEST-2602: Skulled Death (Keep 0)
**Category:** Skull
**ScapeAPI Command:** `hp` (die while skulled)
**Location:** Wilderness
**Requirements:** Skull status (from attacking a player)

**Steps:**
1. Get skulled (attack another player in wilderness)
2. Die while skulled
3. Check items kept: 0 (1 with Protect Item)

**Expected Tick Data:**
- Skulled death: keep 0 items
- With Protect Item prayer: keep 1 item
- ALL other items dropped to killer (in PvP)
- Skull timer: 20 minutes, resets on each new attack
- Skull icon visible above head

**Verification:**
- 0 items kept when skulled
- 1 item with Protect Item
- All items go to killer in PvP

**ScapeAPI Equivalent:**
```
# Skulled death
# Keep 0 items (1 with Protect Item)
```

---

### TEST-2603: Gravestone Timer
**Category:** Gravestone
**ScapeAPI Command:** N/A
**Location:** Any dangerous PvM area
**Requirements:** Items to lose

**Steps:**
1. Die to a monster (not PvP)
2. Record gravestone spawn location and tick
3. Timer: 15 minutes to reclaim
4. Return and collect items from gravestone
5. Record tick of collection

**Expected Tick Data:**
- Gravestone spawns at death tile on death tick
- Timer: 15 minutes (1500 ticks)
- Items inside gravestone are safe during timer
- After timer expires: items may go to Death's office
- Gravestone visible to other players (they cannot loot)

**Verification:**
- 15-minute timer from death tick
- Items safe inside gravestone
- Can reclaim for free at gravestone
- Death's office holds items after gravestone expires

**ScapeAPI Equivalent:**
```
# Die
# Gravestone at death location
# 15 minutes to reclaim
```

---

### TEST-2604: Death's Office Reclaim Fee
**Category:** Death Cost
**ScapeAPI Command:** N/A
**Location:** Death's office
**Requirements:** Items lost from a death, gravestone expired

**Steps:**
1. Die and let gravestone expire
2. Visit Death's office
3. Check reclaim fee for each item
4. Pay and reclaim

**Expected Tick Data:**
- Fee based on item GE value
- Base fee: ~5% of item value
- Fee capped at a maximum per item
- Total fee capped globally
- Items held for 24 hours in Death's office
- After 24 hours: items lost permanently

**Verification:**
- Fee calculation matches expected percentage
- Fee cap applied
- Items returned on payment

**ScapeAPI Equivalent:**
```
# Visit Death's office
# Pay fee to reclaim items
# Fee based on item value
```

---

### TEST-2605: Safe Death (Minigame)
**Category:** Safe Deaths
**ScapeAPI Command:** `hp`
**Location:** Castle Wars, Pest Control, LMS
**Requirements:** Access to a minigame

**Steps:**
1. Enter a safe-death minigame
2. Die during the minigame
3. Verify all items are kept

**Expected Tick Data:**
- Safe death: keep ALL items
- Respawn inside the minigame area
- Stats restored on respawn
- No gravestone, no death cost
- Kill credit may count for minigame points

**Verification:**
- All items retained
- Stats fully restored
- No financial penalty

**ScapeAPI Equivalent:**
```
# Die in minigame
# All items kept
# Stats restored
# Respawn in minigame area
```

---

### TEST-2606: Protect Item Prayer (Extra Item Kept)
**Category:** Item Protection
**ScapeAPI Command:** `pray protect item`
**Location:** Any dangerous area
**Requirements:** 25 Prayer

**Steps:**
1. Activate Protect Item prayer
2. Die (unskulled)
3. Verify 4 items kept instead of 3

**Expected Tick Data:**
- Without Protect Item: 3 items kept
- With Protect Item: 4 items kept
- Skulled without: 0 items kept
- Skulled with Protect Item: 1 item kept
- Prayer must be active at the moment of death

**Verification:**
- Exactly 1 additional item saved
- Must be active at death tick
- Smite can drain prayer to 0, preventing Protect Item

**ScapeAPI Equivalent:**
```
pray protect item
# Die
# 4 items kept instead of 3
```

---

### TEST-2607: Untradeable Item Behavior on Death
**Category:** Untradeables
**ScapeAPI Command:** N/A
**Location:** Any dangerous area
**Requirements:** Untradeable items (defender, fire cape, etc.)

**Steps:**
1. Die with untradeable items
2. Check where untradeables went
3. Record their state (broken, kept, or lost)

**Expected Tick Data:**
- Most untradeables are kept on death (always protected)
- Some break on death (e.g., void): requires repair
- Void: breaks, repair at NPC for GP
- Fire cape: kept on death (always)
- Defender: kept on death (always)
- PvP deaths: untradeables convert to coins for the killer

**Verification:**
- Untradeable behavior matches per-item rules
- Broken items need repair
- PvP converts to coins for killer

**ScapeAPI Equivalent:**
```
# Die with untradeables
# Most are kept
# Some break and need repair
```

---

### TEST-2608: Hardcore Ironman Death
**Category:** HCIM
**ScapeAPI Command:** N/A
**Location:** Any dangerous area
**Requirements:** Hardcore Ironman account

**Steps:**
1. Die on a Hardcore Ironman account
2. Record account status change
3. Verify HCIM status lost (becomes regular Ironman)

**Expected Tick Data:**
- First death: HCIM status removed, becomes regular Ironman
- All items follow normal death rules
- HCIM hiscores: ranking frozen at death KC/XP
- Cannot regain HCIM status
- Safe deaths do NOT affect HCIM status

**Verification:**
- HCIM -> regular Ironman on dangerous death
- Safe death areas are truly safe for HCIM
- Hiscores frozen

**ScapeAPI Equivalent:**
```
# HCIM dies
# Status changes to regular Ironman
# Cannot recover HCIM status
```

---

### TEST-2609: UIM Death (No Bank)
**Category:** UIM
**ScapeAPI Command:** N/A
**Location:** Any dangerous area
**Requirements:** Ultimate Ironman account

**Steps:**
1. Die on a UIM (no bank access)
2. Record item behavior
3. Check Death's office for items

**Expected Tick Data:**
- UIM has no bank: all items in inventory/equipment
- On death: items go to gravestone (same as regular)
- Items at Death's office if gravestone expires
- Looting bag items also go to gravestone
- UIM death is more punishing due to carrying everything

**Verification:**
- Same gravestone mechanics as regular accounts
- All carried items at risk
- No bank to fall back on

**ScapeAPI Equivalent:**
```
# UIM death
# All items at gravestone
# No bank safety net
```

---

### TEST-2610: PvP Loot Key
**Category:** PvP Deaths
**ScapeAPI Command:** N/A
**Location:** Wilderness
**Requirements:** PvP combat, loot keys enabled

**Steps:**
1. Enable loot keys (Wilderness toggle)
2. Kill another player in wilderness
3. Receive loot key instead of individual items
4. Open loot key at a bank

**Expected Tick Data:**
- Loot key: single item containing all dropped items
- Opens at a bank chest to reveal contents
- Saves inventory space during PvP
- One key per kill
- Key is tradeable

**Verification:**
- All victim's dropped items contained in 1 key
- Key opens at bank to retrieve items
- Saves inventory space

**ScapeAPI Equivalent:**
```
# Kill player in wilderness
# Receive loot key
# Open at bank for items
```

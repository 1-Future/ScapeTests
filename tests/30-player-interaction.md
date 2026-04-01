# Player Interaction Tests

## Overview
Players can trade, duel, follow, and fight each other. This file tests trading mechanics, duel arena rules, player following, and consensual PvP interactions.

## Prerequisites
- Another player for interaction tests
- Items to trade
- Combat gear for dueling
- Access to Duel Arena / PvP worlds

---

## Tests

### TEST-3001: Trade Request and Accept
**Category:** Trading
**ScapeAPI Command:** `trade`
**Location:** Grand Exchange or any area
**Requirements:** Two players
**Steps:**
1. Right-click another player, select "Trade"
2. Other player sees trade request
3. They accept, trade window opens
4. Both players add items and accept
**Expected Tick Data:**
- Trade request: 1 tick
- Accept: opens trade window (1 tick)
- Both players add items simultaneously
- Two-screen confirmation: first accept shows summary, second confirms
- Trade completes on double-accept tick
**Verification:**
- Items swap correctly between players
- Both confirm screens required
- Cannot trade more than 28 items per trade
**ScapeAPI Equivalent:**
```
trade player_name
# Add items to trade window
# Confirm twice
```

### TEST-3002: Trade Value Display
**Category:** Trading
**ScapeAPI Command:** `trade`
**Location:** Any area
**Requirements:** Items with known GE values
**Steps:**
1. Open trade window
2. Add items
3. Record displayed trade values
**Expected Tick Data:**
- Trade window shows GE value of offered items
- Warning for uneven trades (value difference notification)
- "Other player is offering more/less valuable items"
- Value calculated per item * quantity
**Verification:**
- Values match GE prices
- Warning triggers for large value differences
**ScapeAPI Equivalent:**
```
trade player_name
# Values displayed in trade window
```

### TEST-3003: Duel Request and Rules
**Category:** Dueling
**ScapeAPI Command:** `duel`
**Location:** Duel Arena (Al Kharid)
**Requirements:** Two players, combat gear
**Steps:**
1. Right-click player, select "Challenge"
2. Set duel rules (no food, no prayer, etc.)
3. Both accept rules
4. Duel begins
**Expected Tick Data:**
- Rule setting: both players configure
- Countdown: 3 ticks after acceptance
- Combat starts after countdown
- Duel ends on death (items returned)
- No items lost in friendly duel
**Verification:**
- Rules enforced (food disabled, prayer disabled, etc.)
- Safe death (items kept)
- Winner declared on death
**ScapeAPI Equivalent:**
```
duel player_name
# Set rules
# Fight
# Winner keeps items (safe death)
```

### TEST-3004: Player Following
**Category:** Following
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** Another player
**Steps:**
1. Right-click player, select "Follow"
2. Walk where they walk
3. Record movement matching behavior
**Expected Tick Data:**
- Following: player walks 1 tick behind the leader
- Follows same path the leader walked
- Stops when leader stops
- Can be cancelled by clicking elsewhere
- Following maintains 1 tile distance
**Verification:**
- 1-tick delay behind leader
- Same path replicated
**ScapeAPI Equivalent:**
```
# Follow another player
# Mirror their movement with 1-tick delay
```

### TEST-3005: Group Ironman Shared Storage
**Category:** Group Modes
**ScapeAPI Command:** N/A
**Location:** Group storage chest
**Requirements:** Group Ironman account
**Steps:**
1. Open group shared storage
2. Deposit items
3. Have group member withdraw
**Expected Tick Data:**
- Shared storage: accessible by all group members
- Items deposited by one member available to all
- Limited capacity
- Cannot trade with non-group players
**Verification:**
- Shared storage works correctly
- Items transfer between group members
**ScapeAPI Equivalent:**
```
# Group ironman shared storage
deposit item
# Group member can withdraw
```

### TEST-3006: Player vs Player Combat Initiation
**Category:** PvP
**ScapeAPI Command:** `attack player`
**Location:** PvP world or wilderness
**Requirements:** PvP-enabled area
**Steps:**
1. Attack another player in wilderness
2. Record skull application
3. Combat begins as normal
**Expected Tick Data:**
- Attacking first: skull applied (20-minute timer)
- Combat uses same formulas as PvM
- Protection prayers reduce damage by 40% (not 100%)
- PJ timer after combat ends
**Verification:**
- Skull on first attack
- 40% prayer protection (not 100%)
- PJ timer enforced
**ScapeAPI Equivalent:**
```
attack player
# Skull applied
# Combat begins
# Prayer reduces 40% damage (not 100%)
```

### TEST-3007: Report Player
**Category:** Moderation
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** None
**Steps:**
1. Right-click a player
2. Select "Report"
3. Choose report reason
4. Submit report
**Expected Tick Data:**
- Report interface opens (client-side)
- Categories: botting, offensive language, scamming, etc.
- Report submitted to moderators
- No immediate in-game effect
**Verification:**
- Report submitted successfully
- Correct categories available
**ScapeAPI Equivalent:**
```
# Report player via interface
# Categories and submission
```

### TEST-3008: Examine Player
**Category:** Information
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** None
**Steps:**
1. Right-click player, select "Examine"
2. Record displayed information
**Expected Tick Data:**
- Examine shows: total level, combat level, quest points
- Custom examine text if set
- No gear details visible (privacy)
- Client-side action (instant, 0 ticks)
**Verification:**
- Correct total level, combat level, QP
**ScapeAPI Equivalent:**
```
# Examine player
# Shows total level and combat level
```

### TEST-3009: Trading Post (GE Alternative)
**Category:** Trading
**ScapeAPI Command:** N/A
**Location:** GE or trading post
**Requirements:** Items to trade
**Steps:**
1. Open trading post/GE
2. Search for an item
3. View offers from other players
**Expected Tick Data:**
- GE serves as the primary trading system
- Asynchronous: offers persist while offline
- Price matching automatic
**Verification:**
- Offers visible and matchable
**ScapeAPI Equivalent:**
```
ge
# Search and trade
```

### TEST-3010: Player Stalking/Harassment Prevention
**Category:** Social
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** Another player
**Steps:**
1. Add player to ignore list
2. Verify their chat messages hidden
3. Verify they can still interact (trade, attack in PvP)
**Expected Tick Data:**
- Ignore list hides chat messages from player
- Does not prevent game interactions (trade requests, combat)
- Private messages blocked from ignored players
- Can remove from ignore list at any time
**Verification:**
- Chat hidden from ignored players
- Game interactions still possible
**ScapeAPI Equivalent:**
```
# Add to ignore list
# Their messages hidden
# Can still interact mechanically
```

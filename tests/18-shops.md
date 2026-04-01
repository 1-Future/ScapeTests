# Shop Tests

## Overview
NPC shops buy and sell items at prices determined by stock levels. Shops have limited stock that restocks over time. Different shop types have different buy/sell rules. This file tests shop pricing, stock mechanics, restock timers, and specialty shop restrictions.

## Prerequisites
- Coins for purchasing
- Items to sell
- Access to various shops (general stores, specialty shops)

---

## Tests

### TEST-1801: General Store Buy Price
**Category:** Pricing
**ScapeAPI Command:** `shop`, `buy`
**Location:** Lumbridge General Store
**Requirements:** Coins

**Steps:**
1. Open the general store
2. Note the buy price of a bronze sword (default stock)
3. Buy one and record price paid
4. Note the price change after purchase (stock decreased)

**Expected Tick Data:**
- Base price = item's base value
- Buy price increases as stock decreases
- Sell price decreases as stock increases
- Price formula: price scales based on stock vs default stock level
- Buying removes from stock, increases price for next buyer

**Verification:**
- Price changes dynamically with stock level
- Lower stock = higher buy price
- Higher stock = lower sell price

**ScapeAPI Equivalent:**
```
shop
# View prices
buy bronze sword
# Price paid at current stock level
shop
# Price should have increased (lower stock)
```

---

### TEST-1802: Selling to a Shop
**Category:** Selling
**ScapeAPI Command:** `sell`
**Location:** General Store
**Requirements:** Items to sell

**Steps:**
1. Sell a lobster to the general store
2. Record coins received
3. Sell another lobster
4. Record coins received (should be slightly less)

**Expected Tick Data:**
- Sell price = fraction of base value
- First lobster sold: higher price
- Each subsequent lobster: lower price (stock increasing = lower sell price)
- General stores buy almost anything
- Specialty stores only buy relevant items

**Verification:**
- Sell price decreases as stock increases
- General stores accept nearly all tradeable items
- Specialty stores reject unrelated items

**ScapeAPI Equivalent:**
```
sell lobster
# Coins received
sell lobster
# Slightly fewer coins (stock increased)
```

---

### TEST-1803: Shop Stock Restock Timer
**Category:** Restocking
**ScapeAPI Command:** `shop`
**Location:** Any shop
**Requirements:** Buy items to deplete stock

**Steps:**
1. Buy all stock of an item
2. Close shop, wait 100 ticks (60 seconds)
3. Reopen shop and check stock

**Expected Tick Data:**
- Shops restock gradually over time
- Restock rate: 1 item per ~100 ticks for default items
- Player-sold items deplete (stock moves toward default)
- Stock moves toward its default value over time
- Rate varies by shop (some restock faster)

**Verification:**
- Stock increases back toward default level over time
- Restock rate is consistent
- Player-sold excess stock decreases toward default

**ScapeAPI Equivalent:**
```
shop
# Stock at 0 after buying all
# Wait 100 ticks
shop
# Stock should have increased by ~1
```

---

### TEST-1804: Specialty Shop Restrictions
**Category:** Shop Types
**ScapeAPI Command:** `shop`, `sell`
**Location:** Varrock Sword Shop
**Requirements:** Swords and non-sword items

**Steps:**
1. Open the Varrock Sword Shop
2. Try to sell a lobster (not a sword)
3. Record error message
4. Sell a bronze sword (valid item)

**Expected Tick Data:**
- Specialty shops only buy items matching their category
- "You can't sell this item to this shop" for invalid items
- Valid items sell at specialty prices (often better than general store)
- Buy prices may also differ from general stores

**Verification:**
- Category restriction enforced
- Error message on invalid item
- Valid items trade at specialty prices

**ScapeAPI Equivalent:**
```
sell lobster
# Error: "Cannot sell this here"
sell bronze sword
# Success, coins received
```

---

### TEST-1805: Ironman Shop Isolation
**Category:** Account Modes
**ScapeAPI Command:** `shop`
**Location:** Any shop on an Ironman account
**Requirements:** Ironman account mode

**Steps:**
1. On a normal account, sell items to a shop
2. On an Ironman account, check the same shop
3. Verify stock levels are independent

**Expected Tick Data:**
- Ironman accounts see isolated shop stock
- Other players' buying/selling does not affect Ironman stock
- Ironman cannot buy items that other players have sold to shops
- Stock levels are personal/separate for Ironman

**Verification:**
- Shop stock is independent for Ironman accounts
- Normal account stock changes do not affect Ironman view
- Ironman can only buy default stock items

**ScapeAPI Equivalent:**
```
# On ironman:
shop
# Stock is isolated from normal accounts
```

---

### TEST-1806: Shop Buy Quantity Options
**Category:** Interface
**ScapeAPI Command:** `buy`
**Location:** Any shop
**Requirements:** Coins, items in stock

**Steps:**
1. Buy 1 item (left click)
2. Buy 5 items (right click -> buy 5)
3. Buy 10 items
4. Buy 50 items (if in stock)

**Expected Tick Data:**
- Buy 1: 1 item, 1 tick
- Buy 5: 5 items, 1 tick (bulk purchase)
- Buy 10: 10 items, 1 tick
- Buy 50: 50 items, 1 tick
- All bulk purchases are instant (single tick)
- Price calculated per item at the current stock level

**Verification:**
- Bulk purchases are instant
- Each item's price may differ (stock changes mid-purchase)
- Total cost = sum of individual prices

**ScapeAPI Equivalent:**
```
buy 5 fire rune
inventory
# 5 fire runes added
# Coins decreased by total cost
```

---

### TEST-1807: Quest-Locked Shop Access
**Category:** Access
**ScapeAPI Command:** `shop`
**Location:** Various quest-locked shops
**Requirements:** Quest completion varies

**Steps:**
1. Try to access a quest-locked shop without the quest
2. Record NPC dialogue/refusal
3. Complete the quest
4. Access the shop successfully

**Expected Tick Data:**
- NPC refuses to trade without quest completion
- Dialogue explains the requirement
- After quest: shop opens normally
- Some shops unlock specific items after quest (not entire shop)

**Verification:**
- Quest requirement enforced by NPC dialogue
- Shop becomes available after quest completion

**ScapeAPI Equivalent:**
```
shop
# "You need to complete [Quest] first"
# After quest: shop opens
```

---

### TEST-1808: High Alch vs Shop Sell Price
**Category:** Pricing Comparison
**ScapeAPI Command:** `sell`, `alch`
**Location:** Any area with shop nearby
**Requirements:** Nature runes, items to compare

**Steps:**
1. Check shop sell price for rune platebody
2. Check high alch value for rune platebody (38,400 gp)
3. Compare which gives more coins

**Expected Tick Data:**
- High alch value: 60% of base price
- Shop sell price: varies based on stock (can be higher or lower than alch)
- General rule: alch value is a floor for valuable items
- Some items are better sold to specialty shops than alched
- Rune platebody alch: 38,400 gp

**Verification:**
- Alch value is fixed (does not change)
- Shop price is dynamic (changes with stock)
- Players should compare before choosing

**ScapeAPI Equivalent:**
```
sell rune platebody
# Coins received (shop price)
alch rune platebody
# 38,400 gp (fixed)
# Compare the two
```

---

### TEST-1809: Free-to-Play Shop Restrictions
**Category:** Membership
**ScapeAPI Command:** `shop`
**Location:** Any F2P shop
**Requirements:** Free account

**Steps:**
1. On F2P, open a shop
2. Check for members-only items (grayed out)
3. Attempt to buy a members item

**Expected Tick Data:**
- Members items show in shops but cannot be purchased by F2P
- "You need to be a member to buy this item"
- F2P items purchasable normally
- Some entire shops are members-only (cannot access at all)

**Verification:**
- Members items visible but not purchasable
- Error message on attempt
- F2P items work normally

**ScapeAPI Equivalent:**
```
shop
# Members items cannot be purchased on F2P
```

---

### TEST-1810: Shop Run (Daily Limited Stock)
**Category:** Limited Stock
**ScapeAPI Command:** `shop`, `buy`
**Location:** Various shops with limited daily stock
**Requirements:** Various

**Steps:**
1. Buy the limited stock item (e.g., battlestaves from Zaff after Varrock diary)
2. Check stock after purchase
3. Wait until next reset and check stock again

**Expected Tick Data:**
- Some shops have daily-reset limited stock
- Zaff: 15/30/60/120 battlestaves per day (based on Varrock diary tier)
- Resets at midnight UTC (00:00 game time)
- Limited items are separate from regular stock
- Popular items for daily profit ("shop runs")

**Verification:**
- Limited stock resets daily at the correct time
- Cannot buy more than the daily limit
- Restock does not happen gradually (full reset at midnight)

**ScapeAPI Equivalent:**
```
buy 15 battlestaff
# Limited stock depleted
# Resets at midnight UTC
```

---

### TEST-1811: Infinite Stock Items
**Category:** Stock Rules
**ScapeAPI Command:** `shop`, `buy`
**Location:** Rune shops (Aubury, Zaff)
**Requirements:** Coins

**Steps:**
1. Open a rune shop
2. Buy 1000 fire runes
3. Check stock level
4. Buy 1000 more

**Expected Tick Data:**
- Some items have infinite stock (runes, basic supplies)
- Stock never depletes no matter how much you buy
- Price stays constant (no supply/demand for infinite stock)
- Always available in any quantity

**Verification:**
- Stock level does not decrease
- Price remains constant
- Can buy unlimited quantity

**ScapeAPI Equivalent:**
```
buy 1000 fire rune
shop
# Fire runes still at infinite stock
buy 1000 fire rune
# Still available
```

---

### TEST-1812: Shop Interface Navigation
**Category:** Interface
**ScapeAPI Command:** `shop`
**Location:** Any shop
**Requirements:** None

**Steps:**
1. Open shop interface
2. Navigate between player inventory and shop stock
3. Right-click items for buy/sell quantities
4. Record available quantity options

**Expected Tick Data:**
- Shop shows two panels: shop stock and player inventory
- Left-click: buy/sell 1
- Right-click options: 1, 5, 10, 50, value, examine
- Value option shows buy/sell price
- Can switch between panels

**Verification:**
- Both panels functional
- Quantity options correct
- Value displays correct prices

**ScapeAPI Equivalent:**
```
shop
# View stock and prices
buy 5 air rune
# Buy 5 at once
```

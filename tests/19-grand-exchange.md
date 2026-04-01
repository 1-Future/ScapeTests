# Grand Exchange Tests

## Overview
The Grand Exchange (GE) is an asynchronous marketplace where players post buy and sell offers. Orders match automatically based on price. A 1% tax applies to sales. This file tests offer creation, price matching, tax mechanics, and buy limits.

## Prerequisites
- GE access (north-west Varrock)
- Coins for buy offers
- Items for sell offers
- GE slots available (8 slots for members)

---

## Tests

### TEST-1901: Create Buy Offer
**Category:** Buy Orders
**ScapeAPI Command:** `ge buy`
**Location:** Grand Exchange
**Requirements:** Coins, free GE slot

**Steps:**
1. Open GE interface
2. Create buy offer: 100 lobsters at 200 gp each
3. Record offer creation tick
4. Check offer status

**Expected Tick Data:**
- Offer created in 1 tick
- 20,000 gp (100 * 200) reserved from inventory/pouch
- Offer shows "In Progress" or "Completed" status
- If matching sell offers exist: fills immediately (partially or fully)
- If no matches: offer waits

**Verification:**
- Coins reserved on offer creation
- Offer visible in GE slot
- Status updates when offers match

**ScapeAPI Equivalent:**
```
ge buy 100 lobster 200
# 20,000 gp reserved
# Offer posted
```

---

### TEST-1902: Create Sell Offer
**Category:** Sell Orders
**ScapeAPI Command:** `ge sell`
**Location:** Grand Exchange
**Requirements:** Items to sell, free GE slot

**Steps:**
1. Create sell offer: 100 lobsters at 180 gp each
2. Record offer creation
3. Check status after posting

**Expected Tick Data:**
- Items removed from inventory on offer creation
- Offer shows in GE slot
- If matching buy offer exists at >= 180 gp: fills immediately
- Tax: 1% of the sale price is deducted from proceeds
- Net proceeds = sale_price * quantity * 0.99

**Verification:**
- Items removed from inventory
- Tax applied on completion (1%)
- Proceeds = quantity * price * 0.99

**ScapeAPI Equivalent:**
```
ge sell 100 lobster 180
# 100 lobsters removed from inventory
# Offer posted
```

---

### TEST-1903: Price Matching (Buy Meets Sell)
**Category:** Matching
**ScapeAPI Command:** `ge`
**Location:** Grand Exchange
**Requirements:** Items or coins

**Steps:**
1. Post a sell offer: 10 lobsters at 150 gp
2. On another account, post buy offer: 10 lobsters at 200 gp
3. Record the matched price

**Expected Tick Data:**
- Matching rule: lowest sell matches highest buy
- Transaction price: the older offer's price wins
- If sell was first (150 gp), buyer pays 150 gp (not 200)
- Buyer gets refund of 50 gp per lobster (200 - 150)
- Seller receives 150 gp per lobster minus 1% tax

**Verification:**
- Older offer's price is the transaction price
- Buyer pays the lower price (gets refund if offered more)
- Seller receives the transaction price minus tax

**ScapeAPI Equivalent:**
```
ge sell 10 lobster 150
# On another account:
ge buy 10 lobster 200
# Transaction at 150 gp each
# Buyer refunded 50 gp each
```

---

### TEST-1904: GE Tax Calculation
**Category:** Tax
**ScapeAPI Command:** `ge`
**Location:** Grand Exchange
**Requirements:** Completed sale

**Steps:**
1. Sell 100 items at 1000 gp each
2. Calculate expected tax: 100 * 1000 * 0.01 = 1000 gp
3. Verify proceeds = 100,000 - 1,000 = 99,000 gp

**Expected Tick Data:**
- Tax rate: 1% of sale value
- Tax is deducted from seller's proceeds
- Buyer pays full price (tax comes from seller)
- Tax acts as a gold sink (coins removed from game)
- Minimum tax: 1 gp per item (items under 100 gp still taxed 1 gp each)

**Verification:**
- Tax = floor(price * 0.01) per item, minimum 1 gp
- Total tax = per_item_tax * quantity
- Proceeds = (price - tax) * quantity

**ScapeAPI Equivalent:**
```
# Sell 100 items at 1000 gp each
# Tax: 100 * 10 = 1000 gp
# Proceeds: 99,000 gp
ge
# Check completed offer, verify coins received
```

---

### TEST-1905: Buy Limit
**Category:** Limits
**ScapeAPI Command:** `ge buy`
**Location:** Grand Exchange
**Requirements:** Coins

**Steps:**
1. Attempt to buy more than the 4-hour buy limit for an item
2. Buy limit for lobsters: 13,000 per 4 hours
3. Buy 13,000 lobsters (fills)
4. Try to buy 1 more (should fail/queue)

**Expected Tick Data:**
- Each item has a 4-hour buy limit
- Common items: 13,000 per 4 hours
- Uncommon items: smaller limits
- Timer resets 4 hours after the first purchase
- Limit is per account, not per GE slot

**Verification:**
- Cannot exceed buy limit within 4-hour window
- Additional offers queue until limit resets
- Different items have different limits

**ScapeAPI Equivalent:**
```
ge buy 13000 lobster 200
# Fills up to buy limit
ge buy 1 lobster 200
# Waits until limit resets (4 hours)
```

---

### TEST-1906: GE Slot Capacity
**Category:** Slots
**ScapeAPI Command:** `ge`
**Location:** Grand Exchange
**Requirements:** Multiple items to trade

**Steps:**
1. Create offers in all 8 GE slots
2. Attempt to create a 9th offer
3. Record error

**Expected Tick Data:**
- Members: 8 GE slots
- F2P: 3 GE slots
- Each slot holds one active offer (buy or sell)
- Cannot create new offers with all slots full
- Must collect or cancel an existing offer to free a slot

**Verification:**
- 8 slots maximum for members
- "All GE slots are in use" when full
- Cancel or collect to free slots

**ScapeAPI Equivalent:**
```
ge
# 8 active offers
# Cannot create 9th
```

---

### TEST-1907: Partial Fill and Collection
**Category:** Partial Orders
**ScapeAPI Command:** `ge`
**Location:** Grand Exchange
**Requirements:** Active offer that partially fills

**Steps:**
1. Post buy offer for 100 lobsters at 200 gp
2. Only 50 are available on the market
3. 50 fill, 50 remain pending
4. Collect the 50 filled lobsters
5. Leave the remaining 50 pending

**Expected Tick Data:**
- Partial fills are allowed
- Can collect filled portion while rest continues
- Coins for unfilled portion remain reserved
- Offer shows "Partially filled" status
- Can cancel remaining portion (refunds reserved coins)

**Verification:**
- Partial collection works correctly
- Remaining offer stays active
- Cancellation refunds correctly

**ScapeAPI Equivalent:**
```
ge buy 100 lobster 200
# 50 fill immediately
ge
# Collect 50 lobsters
# 50 remain pending, 10000 gp still reserved
```

---

### TEST-1908: Cancel Active Offer
**Category:** Cancellation
**ScapeAPI Command:** `ge`
**Location:** Grand Exchange
**Requirements:** Active offer

**Steps:**
1. Create a buy offer
2. Before it fills, cancel it
3. Verify coins are refunded

**Expected Tick Data:**
- Cancel is instant (1 tick)
- Unfilled portion refunded (coins for buy, items for sell)
- Filled portion must still be collected
- GE slot freed after collection
- Cannot cancel a fully completed offer (just collect)

**Verification:**
- Full refund of unfilled portion
- Filled items still available for collection
- Slot freed after full collection

**ScapeAPI Equivalent:**
```
ge buy 100 lobster 200
# Cancel offer
ge
# 20,000 gp refunded (if nothing filled)
# Slot freed
```

---

### TEST-1909: GE Price History
**Category:** Market Data
**ScapeAPI Command:** `ge`
**Location:** Grand Exchange
**Requirements:** None

**Steps:**
1. Look up an item in the GE
2. Check the price graph (30-day, 90-day, 180-day)
3. Note the guide price

**Expected Tick Data:**
- Guide price: average of recent transaction prices
- Price history shows daily average prices over time
- Guide price updates periodically (not every transaction)
- Price graph shows trends
- Volume data may be available

**Verification:**
- Guide price reflects recent market activity
- Historical data is accurate
- Price trends are visible

**ScapeAPI Equivalent:**
```
ge
# Check item price
# Guide price shown
```

---

### TEST-1910: GE Item Restrictions
**Category:** Restrictions
**ScapeAPI Command:** `ge sell`
**Location:** Grand Exchange
**Requirements:** Untradeable items

**Steps:**
1. Try to sell an untradeable item on the GE
2. Record error
3. Try to sell a quest item
4. Record error

**Expected Tick Data:**
- Untradeable items: cannot be listed on GE
- Quest items: cannot be sold
- Ironman accounts: cannot use GE at all
- Some items have trade restrictions (e.g., cannot trade below a minimum price)
- Error message specifies the restriction

**Verification:**
- Untradeable items cannot be listed
- Quest items cannot be listed
- Ironman restriction enforced

**ScapeAPI Equivalent:**
```
ge sell fire cape
# Error: "You cannot sell this item"
```

# Combining Skills Tests

## Overview
Combining skills use the pattern: Primary Input + Secondary Input + Tool/Station = Product + XP. This file tests Herblore, Crafting, Fletching, Smithing (at anvil), and Construction recipes including multi-step crafting, batch processing, and material consumption.

## Prerequisites
- 50+ in each combining skill recommended
- Herbs, vials, secondary ingredients for Herblore
- Gems, gold bars, leather for Crafting
- Logs, bowstrings for Fletching
- Bars and access to an anvil for Smithing
- Planks and nails for Construction

---

## Tests

### TEST-1201: Herblore Potion Making (Two Steps)
**Category:** Herblore
**ScapeAPI Command:** `clean`, `mix`
**Location:** Any bank area
**Requirements:** 38+ Herblore, ranarr weed (grimy), vial of water, snape grass

**Steps:**
1. Clean grimy ranarr weed (26 Herblore, 6.3 XP)
2. Use clean ranarr with vial of water to make unfinished potion
3. Use unfinished potion with snape grass to make prayer potion
4. Record materials consumed and XP gained

**Expected Tick Data:**
- Step 1: Clean herb, 1 tick, 6.3 Herblore XP
- Step 2: Herb + vial of water -> unfinished potion, instant (1 tick)
- Step 3: Unfinished potion + snape grass -> prayer potion(4), 87.5 XP
- Total: grimy ranarr + vial of water + snape grass = prayer potion(4) + 93.8 XP
- Materials all consumed on craft tick

**Verification:**
- Two-step recipe: unfinished potion is an intermediate
- Cannot skip steps (must make unfinished first)
- XP granted at each step

**ScapeAPI Equivalent:**
```
clean ranarr weed
# 6.3 XP
mix ranarr potion (unf) snape grass
# 87.5 XP
inventory
# Prayer potion(4) in inventory
```

---

### TEST-1202: Crafting Gem Cutting
**Category:** Crafting
**ScapeAPI Command:** `craft`
**Location:** Any area
**Requirements:** Chisel, uncut gems

**Steps:**
1. Use chisel on uncut sapphire (20 Crafting, 50 XP)
2. Record cut gem produced and XP
3. Use chisel on uncut diamond (43 Crafting, 107.5 XP)
4. Record results

**Expected Tick Data:**
- Gem cutting: 2 ticks per cut
- Uncut sapphire -> sapphire, 50 XP
- Uncut emerald -> emerald, 67.5 XP
- Uncut ruby -> ruby, 85 XP
- Uncut diamond -> diamond, 107.5 XP
- Uncut dragonstone -> dragonstone, 137.5 XP
- No failure chance for gem cutting

**Verification:**
- Fixed XP per gem type
- 2-tick cutting speed
- No failure possible
- Chisel is not consumed

**ScapeAPI Equivalent:**
```
craft sapphire
skills
# 50 Crafting XP per sapphire cut
```

---

### TEST-1203: Fletching Bow Making (Two Steps)
**Category:** Fletching
**ScapeAPI Command:** `fletch`
**Location:** Any area
**Requirements:** Knife, logs, bowstring

**Steps:**
1. Use knife on maple log to create maple longbow (u) (55 Fletching, 58.3 XP)
2. Use bowstring on maple longbow (u) to create maple longbow (55 Fletching, 58.3 XP)
3. Record total materials and XP

**Expected Tick Data:**
- Step 1: Knife + log -> unstrung bow, 3 ticks, 58.3 XP
- Step 2: Bowstring + unstrung bow -> strung bow, 2 ticks, 58.3 XP
- Total: 1 log + 1 bowstring = 1 maple longbow + 116.6 XP
- Batch processing available: make all in one go

**Verification:**
- Two-step process required
- XP split across both steps
- Knife not consumed, bowstring consumed

**ScapeAPI Equivalent:**
```
fletch maple longbow (u)
# 58.3 XP
fletch maple longbow
# 58.3 XP (adds bowstring)
```

---

### TEST-1204: Smithing at Anvil
**Category:** Smithing
**ScapeAPI Command:** `smith`
**Location:** Varrock anvil (west bank)
**Requirements:** Hammer, bars

**Steps:**
1. Use hammer on rune bar at anvil (99 Smithing for rune items)
2. Select rune platebody (5 rune bars, 375 XP)
3. Record bars consumed, item produced, and XP

**Expected Tick Data:**
- Anvil smithing: 3 ticks per item
- Rune platebody: 5 rune bars, 99 Smithing, 375 XP
- Rune scimitar: 2 rune bars, 90 Smithing, 150 XP
- Batch production: can smith multiple if enough bars
- Hammer not consumed
- Must be adjacent to an anvil

**Verification:**
- Correct bar consumption per item
- Correct XP per item
- Level requirement enforced
- Hammer required in inventory

**ScapeAPI Equivalent:**
```
smith rune platebody
inventory
# 5 rune bars consumed
# Rune platebody produced
skills
# 375 Smithing XP
```

---

### TEST-1205: Crafting Jewelry
**Category:** Crafting
**ScapeAPI Command:** `craft`
**Location:** Any furnace
**Requirements:** Gold bar, gem, jewelry mould

**Steps:**
1. Use gold bar on furnace with sapphire in inventory
2. Select "Sapphire ring" (20 Crafting, 40 XP)
3. Record materials consumed and product

**Expected Tick Data:**
- Gold bar + sapphire -> sapphire ring, 40 Crafting XP
- Gold bar + sapphire -> sapphire necklace, 65 Crafting XP
- Gold bar + sapphire -> sapphire amulet (u), 65 Crafting XP
- Mould required in inventory (ring mould, necklace mould, amulet mould)
- 3 ticks per craft

**Verification:**
- Correct material consumption
- Mould required but not consumed
- XP matches per recipe

**ScapeAPI Equivalent:**
```
craft sapphire ring
inventory
# Gold bar and sapphire consumed
# Sapphire ring produced
skills
# 40 Crafting XP
```

---

### TEST-1206: Batch Crafting Interface
**Category:** Batch Processing
**ScapeAPI Command:** `craft` (batch)
**Location:** Any crafting station
**Requirements:** Multiple sets of materials

**Steps:**
1. Have 14 gold bars and 14 sapphires
2. Use gold bar on furnace
3. Select "Make All" for sapphire rings
4. Record how many are crafted and total time

**Expected Tick Data:**
- Batch crafting: player automatically repeats the action
- 3 ticks per craft * 14 crafts = 42 ticks (25.2 seconds)
- Interface options: Make 1, Make 5, Make 10, Make X, Make All
- Crafting stops when materials run out or inventory is full
- Can be interrupted by movement or other actions

**Verification:**
- All 14 crafted without additional clicks
- Stops automatically when materials exhausted
- Each craft gives the correct XP

**ScapeAPI Equivalent:**
```
# Batch craft 14 sapphire rings
craft sapphire ring
# Automatically repeats until materials gone
```

---

### TEST-1207: Fletching Arrow Making
**Category:** Fletching
**ScapeAPI Command:** `fletch`
**Location:** Any area
**Requirements:** Arrow shafts, feathers, arrowheads

**Steps:**
1. Use feathers on arrow shafts to make headless arrows (1 Fletching, 1 XP per 15)
2. Use arrowheads on headless arrows to make arrows (various levels)
3. Record quantities: 15 shafts + 15 feathers = 15 headless arrows

**Expected Tick Data:**
- Arrow shaft creation: knife + log = 15 arrow shafts, 5 XP
- Headless arrows: 15 shafts + 15 feathers = 15 headless arrows, 15 XP
- Iron arrows: 15 headless + 15 iron arrowheads = 15 iron arrows, 37.5 XP
- All arrow operations process 15 at a time
- 2 ticks per batch of 15

**Verification:**
- Arrows are made in batches of 15
- Materials consumed in sets of 15
- XP per batch matches

**ScapeAPI Equivalent:**
```
fletch headless arrow
# 15 arrows made per action
# 15 XP per batch
fletch iron arrow
# 37.5 XP per batch of 15
```

---

### TEST-1208: Herblore Cleaning Speed
**Category:** Herblore
**ScapeAPI Command:** `clean`
**Location:** Any area
**Requirements:** Grimy herbs in inventory

**Steps:**
1. Fill inventory with 28 grimy ranarr weeds
2. Clean them one by one
3. Record tick timing per clean

**Expected Tick Data:**
- Herb cleaning: 1 tick per clean (fastest possible action)
- 28 herbs cleaned in 28 ticks (16.8 seconds)
- Each clean: grimy herb -> clean herb + XP
- Grimy ranarr -> clean ranarr, 6.3 XP
- Grimy toadflax -> clean toadflax, 8 XP
- Can be spam-clicked for near-instant cleaning

**Verification:**
- 1-tick cleaning speed
- Correct XP per herb type
- Herb is replaced in the same inventory slot

**ScapeAPI Equivalent:**
```
clean ranarr weed
# 1 tick per clean
# 6.3 XP each
skills
```

---

### TEST-1209: Construction Furniture Building
**Category:** Construction
**ScapeAPI Command:** `house`
**Location:** Player-owned house (building mode)
**Requirements:** 33+ Construction, oak planks, saw, hammer

**Steps:**
1. Enter POH in building mode
2. Click an empty hotspot
3. Build oak larder (33 Construction, 8 oak planks, 480 XP)
4. Record materials consumed and XP

**Expected Tick Data:**
- Building takes 3-4 ticks
- 8 oak planks consumed from inventory
- Saw and hammer required (not consumed)
- 480 Construction XP granted on build completion
- Furniture appears in the hotspot

**Verification:**
- Correct plank consumption
- Cannot build without required materials
- Cannot build without required Construction level
- Saw and hammer must be in inventory

**ScapeAPI Equivalent:**
```
house
# Enter build mode
# Build furniture at hotspot
# 480 XP for oak larder
```

---

### TEST-1210: Crafting Leather Armor
**Category:** Crafting
**ScapeAPI Command:** `craft`
**Location:** Any area
**Requirements:** Needle, thread, leather

**Steps:**
1. Use needle on leather
2. Select "Leather body" (14 Crafting, 25 XP)
3. Record materials consumed

**Expected Tick Data:**
- Leather body: 1 leather, 25 Crafting XP
- Leather chaps: 1 leather, 27 Crafting XP
- Green d'hide body: 3 green dragon leather, 186 Crafting XP
- Needle required (not consumed usually, small chance to break)
- Thread consumed (1 thread per craft, thread stack = 5 uses)
- 3 ticks per craft

**Verification:**
- Leather consumed correctly
- Thread consumed (check thread stack decreases)
- Needle has small break chance

**ScapeAPI Equivalent:**
```
craft leather body
inventory
# 1 leather consumed
# Leather body produced
skills
# 25 Crafting XP
```

---

### TEST-1211: Crafting Rune Failure (Crushed Gem)
**Category:** Failure Mechanics
**ScapeAPI Command:** `craft`
**Location:** Any area
**Requirements:** Low Crafting level, chisel, opal

**Steps:**
1. At low Crafting level, cut a gem that can fail
2. Record failures (crushed gem produced)
3. Compare with higher level attempts

**Expected Tick Data:**
- Some gem cutting has a failure chance at low levels
- Failure produces "crushed gem" instead of the cut gem
- No XP on failure
- Material (uncut gem) is consumed on failure
- Higher Crafting level = lower failure chance

**Verification:**
- Failure produces crushed gem
- Material consumed regardless
- No XP on failure

**ScapeAPI Equivalent:**
```
craft opal
# May produce crushed gem at low levels
inventory
```

---

### TEST-1212: Herblore Potion Doses and Decanting
**Category:** Herblore
**ScapeAPI Command:** `mix`
**Location:** Grand Exchange (decanting NPC)
**Requirements:** Potions with various doses

**Steps:**
1. Create a prayer potion (4 doses)
2. Drink 2 doses (now prayer potion (2))
3. Visit the decanting NPC at Grand Exchange
4. Decant potions to consolidate doses

**Expected Tick Data:**
- Potions come in 4-dose, 3-dose, 2-dose, 1-dose versions
- Each dose heals/boosts the same amount
- Decanting NPC combines partial potions into full ones
- Example: two (2) potions -> one (4) potion + empty vial
- Decanting is instant (1 tick)

**Verification:**
- Doses combine correctly (math checks out)
- Empty vials returned for unused doses
- Decanting NPC handles all potion types

**ScapeAPI Equivalent:**
```
drink prayer potion
drink prayer potion
# Now at 2 doses
# Decant to consolidate
```

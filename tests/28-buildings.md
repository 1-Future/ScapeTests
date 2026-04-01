# Buildings Tests

## Overview
Buildings use edge-based wall collision, doors that toggle state, and rooms defined by enclosed wall sections. This file tests wall clipping, door mechanics, window behavior, and building interaction.

## Prerequisites
- Access to buildings with doors, windows, and walls (Lumbridge castle, Varrock)
- No specific stats required

---

## Tests

### TEST-2801: Wall Collision (Edge-Based)
**Category:** Walls
**ScapeAPI Command:** `pos`
**Location:** Lumbridge castle interior
**Requirements:** None
**Steps:**
1. Stand inside a building next to a wall
2. Attempt to walk through the wall tile edge
3. Verify blocked
**Expected Tick Data:**
- Wall collision is per-edge, not per-tile
- A tile can have walls on N, S, E, W edges independently
- Walking perpendicular to a wall edge is blocked
- Walking parallel to a wall is allowed
**Verification:**
- Edge-based collision correctly blocks movement
- Can walk along walls but not through them
**ScapeAPI Equivalent:**
```
pos
w
# Blocked by wall on west edge
pos
# Position unchanged
```

### TEST-2802: Door Open/Close Toggle
**Category:** Doors
**ScapeAPI Command:** `open door`, `close door`
**Location:** Any building with doors
**Requirements:** None
**Steps:**
1. Stand adjacent to a closed door
2. Open the door (1 tick)
3. Walk through (1 tile move)
4. Close the door behind you (1 tick)
**Expected Tick Data:**
- Door toggle: 1 tick
- Open door removes collision from that edge
- Closed door adds collision
- Some doors close automatically after ~30-60 ticks
**Verification:**
- Door state changes collision immediately
- Auto-close timer for some doors
**ScapeAPI Equivalent:**
```
open door
n
close door
```

### TEST-2803: Gate Mechanics (Double Door)
**Category:** Doors
**ScapeAPI Command:** `open gate`
**Location:** Lumbridge cow pen
**Requirements:** None
**Steps:**
1. Open the double gate at cow pen
2. Walk through
3. Observe both gate tiles become passable
**Expected Tick Data:**
- Gates occupy 2 tiles
- Both tiles become passable on open
- Same auto-close timer as single doors
**Verification:**
- Both gate tiles passable simultaneously
**ScapeAPI Equivalent:**
```
open gate
e
# Walk through double gate
```

### TEST-2804: Window Behavior (Visual Only)
**Category:** Windows
**ScapeAPI Command:** N/A
**Location:** Any building with windows
**Requirements:** None
**Steps:**
1. Examine a window in a building wall
2. Try to interact with it
3. Try to walk through it
**Expected Tick Data:**
- Windows are visual elements on wall edges
- Do not affect collision (wall edge still blocks)
- Not interactable in most cases
- Line-of-sight may pass through windows (for ranged/magic)
**Verification:**
- Windows do not affect movement collision
- Wall edge still blocks walking
**ScapeAPI Equivalent:**
```
# Windows are visual only
# Wall collision still applies
```

### TEST-2805: Staircase Floor Change
**Category:** Floors
**ScapeAPI Command:** `pos`
**Location:** Lumbridge castle stairs
**Requirements:** None
**Steps:**
1. Use staircase to go up
2. Record plane change
3. Use staircase to go down
4. Record plane change
**Expected Tick Data:**
- Staircase: 2-3 tick animation
- Plane changes by 1 (up or down)
- Player position may shift on the target floor
- Staircase is bidirectional (up and down options)
**Verification:**
- Plane increments/decrements by 1
- Position consistent between floors
**ScapeAPI Equivalent:**
```
pos
# (x, y, 0)
# Use stairs up
pos
# (x, y, 1)
```

### TEST-2806: Ladder Interaction
**Category:** Vertical Movement
**ScapeAPI Command:** `pos`
**Location:** Any ladder
**Requirements:** None
**Steps:**
1. Climb up a ladder
2. Record position and plane change
3. Climb down
**Expected Tick Data:**
- Ladder: similar to staircase (2-3 ticks)
- May teleport to different coordinates (unlike stairs)
- Options: Climb-up, Climb-down
**Verification:**
- Correct plane and position change
**ScapeAPI Equivalent:**
```
# Climb ladder
pos
# New position and plane
```

### TEST-2807: Trapdoor Entry
**Category:** Vertical Movement
**ScapeAPI Command:** `open`, `pos`
**Location:** Trapdoor locations
**Requirements:** None
**Steps:**
1. Open a trapdoor (if closed)
2. Climb down
3. Record position change (may enter a dungeon area)
**Expected Tick Data:**
- Some trapdoors need to be opened first (1 tick)
- Climbing down: 2-3 ticks
- May teleport to completely different coordinates (dungeon)
**Verification:**
- Trapdoor open state persists
- Destination coordinates are correct
**ScapeAPI Equivalent:**
```
open trapdoor
pos
# Climb down
pos
# Dungeon coordinates
```

### TEST-2808: Bank Booth Interaction Distance
**Category:** Interaction
**ScapeAPI Command:** `bank`
**Location:** Any bank
**Requirements:** None
**Steps:**
1. Stand 2 tiles from bank booth, try to bank
2. Player walks adjacent then opens bank
3. Stand adjacent, bank opens immediately
**Expected Tick Data:**
- Must be adjacent (1 tile) to interact with bank booth
- If farther: player walks to adjacent tile first
- Bank opens on the tick player reaches adjacent tile
**Verification:**
- 1-tile interaction range
- Auto-walk to interact
**ScapeAPI Equivalent:**
```
bank
# Player walks to booth if needed
# Bank opens when adjacent
```

### TEST-2809: Large Object Interaction Tiles
**Category:** Object Size
**ScapeAPI Command:** `nearby`
**Location:** Mining rocks, trees (2x2+ objects)
**Requirements:** None
**Steps:**
1. Find a large object (e.g., yew tree, 2x2 tiles)
2. Interact from different adjacent tiles
3. Verify interaction works from any adjacent tile
**Expected Tick Data:**
- Large objects have multiple interactable edges
- Can interact from any adjacent tile
- Pathfinding routes to nearest interactable edge
**Verification:**
- All adjacent tiles allow interaction
- Pathfinding selects nearest approach
**ScapeAPI Equivalent:**
```
nearby
# Shows object positions and sizes
chop yew tree
# Interact from any adjacent tile
```

### TEST-2810: Object Respawn After Interaction
**Category:** Object State
**ScapeAPI Command:** `nearby`
**Location:** Any depletable object (rock, tree)
**Requirements:** Appropriate tool
**Steps:**
1. Mine a rock until depleted
2. Record depletion tick (object changes to depleted state)
3. Wait for respawn
4. Record respawn tick (object changes back to active state)
**Expected Tick Data:**
- Depleted objects change visual appearance
- Cannot interact during depleted state
- Respawn timer starts on depletion tick
- Object returns to original state on respawn
**Verification:**
- Consistent respawn timer
- State change is visible and functional
**ScapeAPI Equivalent:**
```
mine iron ore
# Rock depletes
# Wait 9 ticks
mine iron ore
# Rock respawned, can mine again
```

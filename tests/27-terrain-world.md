# Terrain and World Tests

## Overview
The OSRS world is tile-based with chunks, elevation layers (planes), and collision maps. This file tests tile movement, chunk boundaries, elevation changes, water tiles, and area boundary behavior.

## Prerequisites
- Access to various world locations (multi-elevation areas, water crossings)
- No specific stats required for most tests

---

## Tests

### TEST-2701: Tile-Based Movement Verification
**Category:** Tiles
**ScapeAPI Command:** `pos`
**Location:** Any flat area
**Requirements:** None

**Steps:**
1. Record position (x, y, plane)
2. Walk 1 tile north
3. Record new position: y should increase by 1

**Expected Tick Data:**
- World is a grid of 1x1 tiles
- Each tile has coordinates (x, y, plane)
- Movement is always tile-to-tile (no sub-tile positions)
- Plane 0 = ground level, plane 1 = first floor, etc.

**Verification:**
- Position changes by exactly 1 per tile moved
- No fractional tile positions exist

**ScapeAPI Equivalent:**
```
pos
# (3222, 3218, 0)
n
pos
# (3222, 3219, 0)
```

---

### TEST-2702: Chunk Boundaries
**Category:** Chunks
**ScapeAPI Command:** `pos`, `map`
**Location:** Any area
**Requirements:** None

**Steps:**
1. Walk across a chunk boundary (chunks are 64x64 or 8x8 regions)
2. Record loading behavior
3. Verify seamless movement

**Expected Tick Data:**
- Map chunks load/unload as player moves
- 104x104 tile area loaded around player (13x13 chunks of 8x8)
- Chunk boundaries are invisible to the player
- No movement delay at chunk edges
- NPCs/items in unloaded chunks are not processed

**Verification:**
- Seamless movement across chunk boundaries
- No gameplay interruption
- Objects load/unload with chunks

**ScapeAPI Equivalent:**
```
pos
# Walk across chunk boundary
pos
# No interruption, seamless
```

---

### TEST-2703: Elevation (Plane/Floor) Changes
**Category:** Elevation
**ScapeAPI Command:** `pos`, `layer`
**Location:** Lumbridge Castle (has stairs between floors)
**Requirements:** None

**Steps:**
1. Stand on ground floor (plane 0)
2. Climb stairs
3. Record plane change (plane 1)
4. Climb again to second floor (plane 2)

**Expected Tick Data:**
- Plane 0: ground level
- Plane 1: first floor
- Plane 2: second floor
- Plane 3: third floor (rarely used)
- Stairs/ladders change plane value
- 2-3 ticks per stair climb

**Verification:**
- Plane value changes on stair/ladder use
- Correct floor rendered for each plane
- Cannot walk between planes without stairs/ladders

**ScapeAPI Equivalent:**
```
pos
# (x, y, 0)
# Climb stairs
pos
# (x, y, 1)
layer
# Shows current plane
```

---

### TEST-2704: Collision Map (Wall Blocking)
**Category:** Collision
**ScapeAPI Command:** `pos`
**Location:** Any building with walls
**Requirements:** None

**Steps:**
1. Stand inside a building
2. Try to walk through a wall
3. Verify movement is blocked
4. Walk through an open doorway

**Expected Tick Data:**
- Walls block movement on specific tile edges
- Collision is edge-based (north, south, east, west edges per tile)
- Open doors allow passage
- Closed doors block passage
- Some walls are visual-only (no collision)

**Verification:**
- Cannot walk through walls
- Can walk through open doors
- Collision is per-edge, not per-tile

**ScapeAPI Equivalent:**
```
pos
w
# Blocked by wall: position unchanged
pos
# Same as before
```

---

### TEST-2705: Water Tile Behavior
**Category:** Terrain Types
**ScapeAPI Command:** `pos`
**Location:** Lumbridge river
**Requirements:** None

**Steps:**
1. Walk to the edge of a river
2. Try to walk onto water tiles
3. Verify movement blocked

**Expected Tick Data:**
- Water tiles are impassable by walking
- Requires specific methods to cross: bridge, boat, agility shortcut
- Some water tiles are swimmable (with specific equipment/quest)
- Underwater areas use separate plane system

**Verification:**
- Cannot walk onto water tiles
- Must use crossing methods
- Pathfinding routes around water

**ScapeAPI Equivalent:**
```
# Try to walk onto water
# Movement blocked
# Must find bridge or boat
```

---

### TEST-2706: Area Boundary Detection
**Category:** Boundaries
**ScapeAPI Command:** `pos`, `map`
**Location:** Wilderness ditch, Morytania border
**Requirements:** None

**Steps:**
1. Walk to the wilderness ditch
2. Cross the ditch (confirmation dialog)
3. Record area change (safe -> dangerous)
4. Observe wilderness level overlay appear

**Expected Tick Data:**
- Area boundaries trigger zone changes
- Wilderness ditch: confirmation dialog before crossing
- Wilderness overlay appears showing current level
- Area boundaries may change music, combat rules, etc.
- Some boundaries require quests or items to cross

**Verification:**
- Area transition detected on crossing tick
- Overlay/UI updates for new area
- Rules change based on area type

**ScapeAPI Equivalent:**
```
pos
# Cross wilderness ditch
pos
# Now in wilderness
# Wilderness level displayed
```

---

### TEST-2707: Underground Areas (Dungeon Access)
**Category:** Dungeons
**ScapeAPI Command:** `pos`
**Location:** Lumbridge Swamp dungeon entrance
**Requirements:** Rope (for first entry to some dungeons)

**Steps:**
1. Enter a dungeon (ladder, trapdoor, or cave entrance)
2. Record position change
3. Verify underground plane/coordinates

**Expected Tick Data:**
- Dungeons may use different coordinates (not directly below surface)
- Entry animation: 2-3 ticks for ladder/trapdoor
- Some dungeons require light source (darkness mechanic)
- Darkness without light: random damage from bugs
- Dungeon areas have their own collision maps

**Verification:**
- Coordinates change on dungeon entry
- Light source mechanic applies where required
- Separate collision map for dungeon

**ScapeAPI Equivalent:**
```
pos
# Enter dungeon
pos
# Different coordinates (underground area)
```

---

### TEST-2708: Instance Separation
**Category:** Instancing
**ScapeAPI Command:** `nearby`
**Location:** Any instanced area (boss instance, quest instance)
**Requirements:** Instance access

**Steps:**
1. Enter an instance
2. Verify no other players visible
3. Leave instance, verify normal world

**Expected Tick Data:**
- Instances are separate copies of an area
- Only instance members can see each other
- Items dropped in instances only exist there
- Instance may collapse after a timer
- NPCs in instances are independent

**Verification:**
- Complete isolation from main world
- Items and NPCs are instance-specific
- Instance collapses on timer/exit

**ScapeAPI Equivalent:**
```
# Enter instance
nearby
# Only instance-specific NPCs visible
# No other players
```

---

### TEST-2709: World Map Coordinates
**Category:** Navigation
**ScapeAPI Command:** `pos`, `map`
**Location:** Various known locations
**Requirements:** None

**Steps:**
1. Stand at Lumbridge spawn, record coordinates
2. Stand at Varrock center, record coordinates
3. Stand at Falador center, record coordinates
4. Verify coordinates match known values

**Expected Tick Data:**
- Lumbridge spawn: approximately (3222, 3218, 0)
- Varrock center: approximately (3212, 3424, 0)
- Falador center: approximately (2964, 3378, 0)
- Coordinates increase west-to-east (x) and south-to-north (y)

**Verification:**
- Known coordinates match for major landmarks
- Coordinate system is consistent

**ScapeAPI Equivalent:**
```
pos
# Lumbridge: ~(3222, 3218, 0)
teleport varrock
pos
# Varrock: ~(3212, 3424, 0)
```

---

### TEST-2710: Tile Object Interactions
**Category:** World Objects
**ScapeAPI Command:** `nearby`
**Location:** Various areas with interactable objects
**Requirements:** None

**Steps:**
1. Find a tree (interactable world object)
2. Record its tile position
3. Interact with it (chop)
4. Verify interaction requires adjacency

**Expected Tick Data:**
- World objects occupy specific tiles
- Must be adjacent to interact (1 tile away)
- Large objects (2x2, 3x3) have multiple interactable tiles
- Objects have specific right-click options (Chop, Mine, Open, etc.)
- Objects can change state (tree -> stump, rock -> depleted)

**Verification:**
- Adjacency required for interaction
- Object state changes on interaction
- Correct tile positions for objects

**ScapeAPI Equivalent:**
```
nearby
# Shows objects and their positions
chop tree
# Must be adjacent
```

---

### TEST-2711: Render Distance and Object Loading
**Category:** Rendering
**ScapeAPI Command:** `nearby`
**Location:** Open area
**Requirements:** None

**Steps:**
1. Walk toward a distant area
2. Record when NPCs/objects become visible
3. Record when they become interactable

**Expected Tick Data:**
- Objects load within the 104x104 tile viewport
- NPCs and objects appear as chunks load
- Objects outside loaded chunks are not processed
- Loading is seamless (no loading screens in overworld)

**Verification:**
- Objects load at correct distance
- No interaction before loading

**ScapeAPI Equivalent:**
```
nearby
# Shows loaded NPCs and objects within range
```

---

### TEST-2712: Minimap vs World Map Accuracy
**Category:** Navigation
**ScapeAPI Command:** `map`, `pos`
**Location:** Various areas
**Requirements:** None

**Steps:**
1. Click a spot on the minimap
2. Record walking destination
3. Click same spot on the world map
4. Verify coordinates match

**Expected Tick Data:**
- Minimap shows ~20-tile radius around player
- World map shows entire game world
- Both use the same coordinate system
- Click-to-walk works from minimap
- World map click sets a destination marker

**Verification:**
- Coordinates consistent between minimap and world map
- Click-to-walk from minimap reaches correct tile

**ScapeAPI Equivalent:**
```
map
# Shows area around player
goto 3200 3200
# Walks to specified coordinates
pos
```

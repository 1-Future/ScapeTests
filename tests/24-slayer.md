# Slayer Tests

## Overview
Slayer is a skill where masters assign tasks to kill specific monsters. Completing tasks earns Slayer XP and points. This file tests task assignment, streak bonuses, point rewards, the reward shop, and Slayer-specific equipment.

## Prerequisites
- Various Slayer levels (recommended 70+)
- Combat stats to kill assigned creatures
- Access to Slayer masters (Turael through Duradel)
- Slayer equipment (nose peg, mirror shield, etc.)

---

## Tests

### TEST-2401: Task Assignment from Slayer Master
**Category:** Task System
**ScapeAPI Command:** `slayer`
**Location:** Slayer master (e.g., Nieve, Duradel)
**Requirements:** Combat level for the master, no current task

**Steps:**
1. Talk to a Slayer master without an active task
2. Request a new assignment
3. Record: creature assigned, quantity, and any special instructions

**Expected Tick Data:**
- Each master has a different task list and weights
- Higher masters assign harder (and better XP) tasks
- Task quantity: random within a range (e.g., 100-200 gargoyles)
- Assignment is instant (dialogue response)
- Task displays in the Slayer gem/helmet

**Verification:**
- Assigned creature is valid for the master's task list
- Quantity is within the expected range
- Task tracks correctly in equipment/interface

**ScapeAPI Equivalent:**
```
slayer
# Shows current task: None
# Get assignment
slayer
# Task: Kill 150 Gargoyles
task
# Confirms: Gargoyles, 150 remaining
```

---

### TEST-2402: Task Kill Count Tracking
**Category:** Task Progress
**ScapeAPI Command:** `task`
**Location:** Assigned creature location
**Requirements:** Active Slayer task

**Steps:**
1. Check current task (e.g., 150 Gargoyles)
2. Kill one gargoyle
3. Check task count (149 remaining)
4. Kill another, verify count decreases

**Expected Tick Data:**
- Task count decrements by 1 per kill
- Decrement on the death tick of the creature
- Chat message: "You still need to slay X [creatures]"
- Every 10 kills or so: reminder message
- At 0 remaining: task complete

**Verification:**
- Count decrements exactly by 1 per kill
- Messages appear at intervals
- Task completes when count reaches 0

**ScapeAPI Equivalent:**
```
task
# 150 Gargoyles remaining
attack gargoyle
# Kill
task
# 149 Gargoyles remaining
```

---

### TEST-2403: Slayer XP Per Kill
**Category:** XP
**ScapeAPI Command:** `skills`
**Location:** Assigned creature location
**Requirements:** Active task, Slayer level for the creature

**Steps:**
1. Record Slayer XP
2. Kill an assigned creature
3. Record new Slayer XP
4. Verify XP = creature's HP

**Expected Tick Data:**
- Slayer XP per kill = creature's hitpoints
- Gargoyle: 105 HP = 105 Slayer XP per kill
- Aberrant Spectre: 90 HP = 90 Slayer XP
- Only on task (off-task kills give no Slayer XP for most creatures)
- XP granted on kill tick

**Verification:**
- Slayer XP exactly equals creature HP
- Only on-task kills grant Slayer XP
- Off-task: only combat XP, no Slayer XP

**ScapeAPI Equivalent:**
```
skills
# Slayer XP before
attack gargoyle
# Kill
skills
# Slayer XP increased by 105 (gargoyle HP)
```

---

### TEST-2404: Task Streak and Point Rewards
**Category:** Streaks
**ScapeAPI Command:** `slayer`
**Location:** Any Slayer master
**Requirements:** Multiple completed tasks

**Steps:**
1. Complete a task, record points received
2. Complete another, record points
3. Track streak: every 10th, 50th, 100th, 250th, 1000th task gives bonus

**Expected Tick Data:**
- Base points per task depend on master (Duradel: 15 base)
- 10th task: 5x points
- 50th task: 15x points
- 100th task: 25x points
- 250th task: 35x points
- 1000th task: 50x points
- Streak resets if you use Turael to cancel a task

**Verification:**
- Base points match the Slayer master tier
- Milestone bonuses apply at correct intervals
- Streak resets on Turael skip

**ScapeAPI Equivalent:**
```
slayer
# Points: X
# Streak: Y tasks
# Complete task
slayer
# Points: X + reward
```

---

### TEST-2405: Slayer Point Shop Purchases
**Category:** Rewards
**ScapeAPI Command:** `slayer`
**Location:** Any Slayer master (reward shop)
**Requirements:** Slayer points

**Steps:**
1. Open the Slayer reward shop
2. Purchase an unlock (e.g., "Bigger and Badder" for 150 points)
3. Verify points deducted
4. Verify unlock is active

**Expected Tick Data:**
- Rewards include: task extensions, blocks, unlocks, cosmetics
- Bigger and Badder (150 points): superior Slayer creatures can spawn
- Broader (300 points): craft broad bolts/arrows
- Block list: 100 points per blocked task
- Points deducted instantly on purchase

**Verification:**
- Correct point cost
- Unlock applies immediately
- Points deducted correctly

**ScapeAPI Equivalent:**
```
slayer
# Points: 200
# Buy "Bigger and Badder" for 150
slayer
# Points: 50
# Superior creatures now enabled
```

---

### TEST-2406: Task Block and Skip
**Category:** Task Management
**ScapeAPI Command:** `slayer`
**Location:** Slayer master
**Requirements:** Slayer points, active task

**Steps:**
1. Get an undesirable task
2. Skip the task for 30 points
3. Get a new task
4. Block a creature for 100 points (permanently skip)

**Expected Tick Data:**
- Skip: 30 points, cancels current task, assigns new one
- Block: 100 points, permanently prevents that creature from being assigned
- Max block list: 6 slots (expandable with quest points)
- Turael reset: free cancel but resets task streak
- Skipping does NOT reset streak (only Turael does)

**Verification:**
- Skip costs 30 points
- Block costs 100 points and is permanent
- Blocked creatures never assigned
- Turael resets streak

**ScapeAPI Equivalent:**
```
slayer
# Skip task for 30 points
# Or block creature for 100 points
task
# New task assigned (skip) or creature permanently blocked
```

---

### TEST-2407: Superior Slayer Creature Spawn
**Category:** Superior Creatures
**ScapeAPI Command:** `attack`
**Location:** Slayer dungeon with assigned creatures
**Requirements:** "Bigger and Badder" unlock, active Slayer task

**Steps:**
1. Kill assigned creatures with "Bigger and Badder" active
2. Watch for superior creature spawn
3. Record spawn rate and superior stats

**Expected Tick Data:**
- Superior spawn chance: 1/200 per on-task kill
- Superior creature: much higher stats, HP, and max hit
- Drops: guaranteed imbued heart/eternal gem/dust battlestaff at shared 1/256 rate
- Superior only spawns while on task
- Only the player who spawned it can attack it

**Verification:**
- Spawn rate approximately 1/200
- Superior has enhanced stats
- Guaranteed roll on superior-only drop table

**ScapeAPI Equivalent:**
```
attack gargoyle
# 1/200 chance: Marble Gargoyle spawns (superior)
# Kill for superior-only loot
```

---

### TEST-2408: Slayer Helm Crafting and Bonus
**Category:** Equipment
**ScapeAPI Command:** `equip`
**Location:** Any area
**Requirements:** 55 Crafting, Slayer helm components, "Malevolent masquerade" unlock

**Steps:**
1. Craft a Slayer helmet from components
2. Equip it
3. Attack on-task creature, record accuracy and damage
4. Attack off-task creature for comparison

**Expected Tick Data:**
- Slayer helm: combines nosepeg, facemask, earmuffs, black mask, enchanted gem
- On-task bonus: +16.67% melee accuracy and damage
- Imbued version (from NMZ): also +15% ranged and magic
- Off-task: functions as a normal helmet (no damage bonus)

**Verification:**
- On-task bonus matches 16.67%
- Off-task: no bonus
- Imbued extends to ranged/magic

**ScapeAPI Equivalent:**
```
equip slayer helm (i)
task
# On task: 16.67% melee bonus, 15% ranged/magic bonus
# Off task: no bonus
```

---

### TEST-2409: Slayer Master Combat Level Requirements
**Category:** Masters
**ScapeAPI Command:** `slayer`
**Location:** Various Slayer masters
**Requirements:** Various combat levels

**Steps:**
1. Try to get a task from Duradel (100 combat + 50 Slayer required)
2. With insufficient stats: NPC refuses
3. With sufficient stats: NPC assigns task

**Expected Tick Data:**
- Turael: no requirements (easiest tasks)
- Mazchna: 20 combat
- Vannaka: 40 combat
- Chaeldar: 70 combat
- Nieve/Steve: 85 combat
- Duradel: 100 combat + 50 Slayer
- Higher master = better tasks and more points

**Verification:**
- Combat level requirement enforced
- Slayer level requirement enforced (Duradel)
- Cannot get tasks from masters above your level

**ScapeAPI Equivalent:**
```
# At 85 combat:
# Nieve: available
# Duradel: "You need 100 combat"
```

---

### TEST-2410: Slayer Equipment Requirements
**Category:** Equipment
**ScapeAPI Command:** `equip`, `attack`
**Location:** Various Slayer dungeons
**Requirements:** Slayer equipment items

**Steps:**
1. Enter Aberrant Spectre room without nose peg
2. Record stat drain effect
3. Equip nose peg, verify protection
4. Enter Basilisk room without mirror shield
5. Record the instant death/damage effect

**Expected Tick Data:**
- Aberrant Spectre without nose peg: stats rapidly drained
- With nose peg/slayer helm: no stat drain
- Basilisk without mirror shield: stats rapidly drained
- Cockatrice without mirror shield: stats drained
- Each creature type requires specific protection

**Verification:**
- Stat drain without protection is severe
- Correct protection item prevents the effect
- Slayer helm counts for all protection types

**ScapeAPI Equivalent:**
```
equip nose peg
attack aberrant spectre
# Stats protected
# Without nose peg: stats drain rapidly
```

---

### TEST-2411: Konar Specific Task Location
**Category:** Task Rules
**ScapeAPI Command:** `task`
**Location:** Konar-assigned location
**Requirements:** Active Konar task

**Steps:**
1. Get a task from Konar (specifies both creature AND location)
2. Kill creatures in the assigned location
3. Try to kill the same creatures in a different location
4. Verify only assigned-location kills count

**Expected Tick Data:**
- Konar assigns creature + specific dungeon/area
- Only kills in the assigned area count toward the task
- Kills elsewhere: no task progress
- Konar tasks also roll the Brimstone key table

**Verification:**
- Task progress only in assigned location
- Brimstone key roll per on-location kill
- No progress at other locations

**ScapeAPI Equivalent:**
```
task
# Kill Hellhounds in Catacombs of Kourend
# Kills in Taverly Dungeon do NOT count
```

---

### TEST-2412: Slayer Partner System
**Category:** Social
**ScapeAPI Command:** `slayer`
**Location:** Any area
**Requirements:** Another player, Slayer gems

**Steps:**
1. Use a Slayer gem to partner with another player
2. Both get the same task from a master
3. Verify shared task progress

**Expected Tick Data:**
- Partners get the same creature assignment
- Kills by either partner count toward both tasks
- Both must use the same Slayer master
- Must be in proximity for shared credit
- Partnership can be ended at any time

**Verification:**
- Same creature assigned to both partners
- Kill credit shared between partners
- Proximity requirement enforced

**ScapeAPI Equivalent:**
```
# Partner with another player
task
# Same task for both
# Shared kill credit
```

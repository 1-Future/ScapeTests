# Chat and Social Tests

## Overview
OSRS has multiple chat channels: public, private, clan, trade, and game messages. Friends and ignore lists manage social connections. This file tests chat mechanics, channel behavior, and social list management.

## Prerequisites
- Friends to test private messaging
- Clan membership for clan chat
- No specific stats required

---

## Tests

### TEST-3101: Public Chat
**Category:** Chat
**ScapeAPI Command:** `say`
**Location:** Any area
**Requirements:** None
**Steps:**
1. Type a message in public chat
2. Record message appearance overhead and in chatbox
3. Note visibility range
**Expected Tick Data:**
- Message appears above player head and in chatbox
- Visible to nearby players (within ~15 tiles)
- Message persists overhead for ~6 seconds
- Chat is rate-limited (anti-spam)
**Verification:**
- Message displays correctly
- Range limitation applies
**ScapeAPI Equivalent:**
```
say hello world
# Message appears in public chat
```

### TEST-3102: Private Message
**Category:** Chat
**ScapeAPI Command:** `pm`
**Location:** Any area
**Requirements:** Friend online
**Steps:**
1. Send private message to a friend
2. Record delivery confirmation
3. Receive reply
**Expected Tick Data:**
- PM delivered instantly regardless of distance
- Sender sees "To [name]: message"
- Receiver sees "From [name]: message"
- PM only works if both sides have friends/PM enabled
**Verification:**
- Instant delivery
- Both sides see the message
**ScapeAPI Equivalent:**
```
pm friend_name hello
# Message sent privately
```

### TEST-3103: Clan Chat
**Category:** Chat
**ScapeAPI Command:** `clan`
**Location:** Any area
**Requirements:** Clan membership
**Steps:**
1. Join a clan chat channel
2. Send a clan message
3. Verify all clan members see it
**Expected Tick Data:**
- Clan messages visible to all members worldwide
- Clan chat has its own tab in chatbox
- Rank system controls who can speak
- Clan chat is separate from the clan system
**Verification:**
- Message visible to all clan members
- Rank permissions enforced
**ScapeAPI Equivalent:**
```
clan hello clan
# Message appears in clan chat for all members
```

### TEST-3104: Friends List Management
**Category:** Social
**ScapeAPI Command:** `friends`
**Location:** Any area
**Requirements:** None
**Steps:**
1. Add a player to friends list
2. Check their online status
3. Remove them from friends list
**Expected Tick Data:**
- Add friend: instant
- Online status shown: online, offline, or in specific world
- Friends list capacity: 400
- Can be set to show/hide world number
**Verification:**
- Correct online status
- Add/remove is instant
**ScapeAPI Equivalent:**
```
friends
# Shows online friends and their worlds
```

### TEST-3105: Ignore List
**Category:** Social
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** None
**Steps:**
1. Add player to ignore list
2. They send you a PM
3. Verify PM is blocked
4. They speak in public chat near you
5. Verify public chat is hidden
**Expected Tick Data:**
- Ignored player's messages hidden in all channels
- They don't know they're ignored
- Ignore list capacity: 400
- Does not prevent game interactions
**Verification:**
- All chat from ignored player hidden
- Game interactions still work
**ScapeAPI Equivalent:**
```
# Ignore player
# Their messages no longer visible
```

### TEST-3106: Trade Chat Channel
**Category:** Chat
**ScapeAPI Command:** N/A
**Location:** Grand Exchange area
**Requirements:** None
**Steps:**
1. Post in trade chat
2. Record where message appears
**Expected Tick Data:**
- Trade channel has wider range than public chat
- Intended for buy/sell advertisements
- Can be filtered/toggled
- GE largely replaced trade chat
**Verification:**
- Trade messages appear in trade channel
**ScapeAPI Equivalent:**
```
# Trade chat messages
```

### TEST-3107: Game Messages
**Category:** System Messages
**ScapeAPI Command:** N/A
**Location:** Any area during gameplay
**Requirements:** Any action that generates a game message
**Steps:**
1. Perform an action (mine ore, kill monster, level up)
2. Record game message in chatbox
**Expected Tick Data:**
- Game messages: red text in chatbox
- Include: "You manage to mine some iron"
- "You just advanced a Mining level!"
- "Your Vorkath kill count is: 100"
- Cannot be hidden (always display)
**Verification:**
- Correct message for each action
- Displayed in red text
**ScapeAPI Equivalent:**
```
mine iron ore
# Game message: "You manage to mine some iron"
```

### TEST-3108: Quick Chat
**Category:** Chat
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** None
**Steps:**
1. Open quick chat interface
2. Select a pre-made message
3. Send it
**Expected Tick Data:**
- Quick chat: pre-defined messages (skill levels, equipment, etc.)
- Can share stats without typing
- Some messages auto-fill with player data
- Available on all accounts including restricted chat accounts
**Verification:**
- Correct pre-made messages available
- Auto-filled data is accurate
**ScapeAPI Equivalent:**
```
# Quick chat: "My Mining level is 72."
```

### TEST-3109: Yell/Broadcast Chat
**Category:** Chat
**ScapeAPI Command:** `yell`
**Location:** Any area
**Requirements:** Varies (some servers restrict yell)
**Steps:**
1. Broadcast a message server-wide
2. Verify all players see it
**Expected Tick Data:**
- Broadcast messages visible to all players on the world
- Used for important announcements
- May be restricted to moderators
- Different from public chat (unlimited range)
**Verification:**
- Server-wide visibility
**ScapeAPI Equivalent:**
```
yell server-wide message
# All players on world see this
```

### TEST-3110: Chat Filter Toggle
**Category:** Settings
**ScapeAPI Command:** N/A
**Location:** Any area
**Requirements:** None
**Steps:**
1. Toggle profanity filter on
2. Type a filtered word
3. Record censored output
4. Toggle filter off
5. Same word displays uncensored
**Expected Tick Data:**
- Profanity filter: replaces flagged words with asterisks
- Client-side setting (receiver's choice)
- Filter on: "****" displayed
- Filter off: original text shown
**Verification:**
- Filter correctly censors flagged words
- Toggle works instantly
**ScapeAPI Equivalent:**
```
# Chat filter toggle
# Affects how received messages display
```

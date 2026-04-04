"""
Inferno Gymnasium Environment — one WebSocket round-trip per step.
Server-side `rl` command does: action + tick + return JSON state.
"""

import gymnasium as gym
import numpy as np
import json
import re
import os
from gymnasium import spaces
from websockets.sync.client import connect
from websockets.exceptions import ConnectionClosed

MOB_TYPE_MAP = {
    'Jal-Nib': 0, 'Jal-MejRah': 1, 'Jal-Ak': 2, 'Jal-ImKot': 3,
    'Jal-Xil': 4, 'Jal-Zek': 5, 'JalTok-Jad': 6, 'TzKal-Zuk': 7,
    'Yt-HurKot': 8, 'JalMejJak': 9,
    'Jal-AkRek-Xil': 10, 'Jal-AkRek-Mej': 11, 'Jal-AkRek-Ket': 12,
}

NUM_ACTIONS = 10  # 0:continue 1:brew 2:restore 3-6:move 7:atk nearest 8:equip bp 9:equip acb


class InfernoEnv(gym.Env):
    metadata = {'render_modes': ['human']}

    CHALLENGES = ['wave35', 'wave63', 'jads', 'zuk', 'gauntlet']

    def __init__(self, host='ws://localhost:2223', render_mode=None, challenge=None):
        super().__init__()
        self.host = host
        self.render_mode = render_mode
        self.ws = None
        self.episode = 0
        self.total_steps = 0
        self.best_wave = 0
        self.prev_wave = 0
        self.prev_hp = 99
        self._show_game = False
        self._base_dir = os.path.dirname(os.path.abspath(__file__))
        self._ep_dir = os.path.join(self._base_dir, 'episodes')
        os.makedirs(self._ep_dir, exist_ok=True)
        self._live_log = os.path.join(self._base_dir, 'live.log')
        self._challenges_file = os.path.join(self._base_dir, 'challenges.json')
        self._ep_file = None
        self._challenge = challenge  # 'wave66', 'jads', 'zuk', 'gauntlet', or None=auto
        self._start_hp = 99

        # 22 floats: hp, maxhp, pp, maxpp, wave, pray_m/r/mel, mob_count, mob_types(13), shield_safe, shield_hp
        self.observation_space = spaces.Box(low=0, high=1, shape=(22,), dtype=np.float32)
        self.action_space = spaces.Discrete(NUM_ACTIONS)

    def _load_challenges(self):
        try:
            with open(self._challenges_file, 'r') as f:
                return json.loads(f.read())
        except:
            return {c: {"attempts":0,"passes":0,"goodPasses":0,"bestDamage":999,"status":"incomplete"} for c in self.CHALLENGES}

    def _save_challenges(self, data):
        try:
            with open(self._challenges_file, 'w') as f:
                f.write(json.dumps(data, indent=2))
        except: pass

    def _pick_next_challenge(self):
        data = self._load_challenges()
        # Pick first incomplete, or wave66 if all complete
        for c in ['wave35', 'wave63', 'jads', 'zuk', 'gauntlet']:
            if data.get(c, {}).get('status') != 'complete':
                return c
        return 'wave66'  # cycle back

    def _record_result(self, challenge, passed, damage_taken):
        data = self._load_challenges()
        if challenge not in data:
            data[challenge] = {"attempts":0,"passes":0,"goodPasses":0,"bestDamage":999,"status":"incomplete"}
        c = data[challenge]
        c['attempts'] += 1
        if passed:
            c['passes'] += 1
            if damage_taken < c['bestDamage']:
                c['bestDamage'] = damage_taken
            if damage_taken <= 20:
                c['goodPasses'] += 1
            # Mark complete after 3 good passes
            if c['goodPasses'] >= 3:
                c['status'] = 'complete'
        self._save_challenges(data)

    def _auto_flag(self, status, wave, damage_taken, hp):
        """Auto-save a flag for every episode end. Queryable by status."""
        flag_dir = os.path.join(self._base_dir, 'flags')
        os.makedirs(flag_dir, exist_ok=True)
        flag = {
            'timestamp': __import__('datetime').datetime.now().isoformat(),
            'episode': self.episode,
            'challenge': self._current_challenge,
            'status': status,  # 'timeout', 'died', 'complete'
            'wave': wave,
            'steps': self.total_steps,
            'damageTaken': damage_taken,
            'hpRemaining': hp,
            'mobsRemaining': self._prev_mobs,
        }
        name = f'{status}_{self.episode}_{self._current_challenge}.json'
        try:
            with open(os.path.join(flag_dir, name), 'w') as f:
                f.write(json.dumps(flag, indent=2))
        except: pass

    def _connect(self):
        if self.ws:
            try: self.ws.close()
            except: pass
        self.ws = connect(self.host)

    def _drain(self, timeout=0.008):
        """Read all pending ws messages, return as list of text strings."""
        msgs = []
        while True:
            try:
                raw = self.ws.recv(timeout=timeout)
                data = json.loads(raw)
                if 'text' in data:
                    msgs.append(data['text'])
                    if self._show_game:
                        txt = data['text']
                        line = txt + '\n'
                        try:
                            if self._ep_file:
                                with open(self._ep_file, 'a', encoding='utf-8') as f:
                                    f.write(line)
                            with open(self._live_log, 'a', encoding='utf-8') as f:
                                f.write(line)
                        except: pass
            except (TimeoutError, ConnectionClosed, json.JSONDecodeError, Exception):
                break
        return msgs

    def _cmd(self, cmd):
        """Send command, return joined response text."""
        try:
            self.ws.send(cmd)
        except Exception:
            return ''
        return '\n'.join(self._drain())

    ACTION_NAMES = [
        'continue',        # 0: let rules handle everything
        'BREW',            # 1: force brew
        'RESTORE',         # 2: force restore
        'move N',          # 3: reposition
        'move S',          # 4
        'move E',          # 5
        'move W',          # 6
        'atk nearest',     # 7: override kill priority
        'equip BP',        # 8: switch to blowpipe
        'equip ACB',       # 9: switch to crossbow
    ]

    def _rl_step(self, action_id, ticks=4):
        """Single round-trip: send rl command, get JSON state back."""
        try:
            self.ws.send(f'rl {action_id} {ticks}')
        except Exception:
            return None

        msgs = self._drain(timeout=0.03)
        state = None
        for msg in msgs:
            # JSON might be on its own line or at the end of a multi-line message
            for line in msg.split('\n'):
                line = line.strip()
                if line.startswith('{'):
                    try:
                        state = json.loads(line)
                    except json.JSONDecodeError:
                        pass
        return state

    def _state_to_obs(self, state):
        if not state:
            return np.zeros(22, dtype=np.float32)

        obs = np.zeros(22, dtype=np.float32)
        obs[0] = state.get('hp', 0) / 99.0
        obs[1] = state.get('maxHp', 99) / 99.0
        obs[2] = state.get('pp', 0) / 99.0
        obs[3] = state.get('maxPp', 99) / 99.0
        obs[4] = state.get('wave', 0) / 69.0
        obs[5] = float(state.get('prayMage', 0))
        obs[6] = float(state.get('prayRange', 0))
        obs[7] = float(state.get('prayMelee', 0))
        obs[8] = min(state.get('mobCount', 0) / 10.0, 1.0)

        for mob_type in state.get('mobTypes', []):
            for name, idx in MOB_TYPE_MAP.items():
                if name in mob_type and idx < 13:
                    obs[9 + idx] = 1.0

        obs[20] = float(state.get('shieldSafe', 0))
        obs[21] = float(state.get('shieldHp', 0))
        return obs

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.episode += 1
        self.total_steps = 0
        self.prev_wave = 0
        self.prev_hp = 99
        self._prev_mobs = 99
        self._show_game = False  # quiet during setup
        # Increment persistent total attempts counter
        self._counter_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'total_attempts.txt')
        try:
            with open(self._counter_file, 'r') as f:
                self.total_attempts = int(f.read().strip()) + 1
            with open(self._counter_file, 'w') as f:
                f.write(str(self.total_attempts))
        except:
            self.total_attempts = self.episode

        self._connect()

        # Login — use timestamp to avoid account collisions
        import time
        name = f'rl{int(time.time() * 1000) % 999999}'
        result = self._cmd(f'register {name} rl123')
        if 'already exists' in result:
            self._cmd(f'login {name} rl123')
        self._drain(timeout=0.05)

        # Admin
        self._cmd('admin')
        r = self._cmd('admin')
        if 'OFF' in r:
            self._cmd('admin')

        # Stats + gear
        for skill in ['attack', 'strength', 'defence', 'hitpoints', 'ranged', 'magic', 'prayer']:
            self._cmd(f'setlevel {skill} 99')
        # Inferno loadout — gearscape.net default
        # Equipment
        self._cmd('give armadyl helmet')
        self._cmd('equip armadyl helmet')
        self._cmd("give ava's assembler")
        self._cmd("equip ava's assembler")
        self._cmd('give necklace of anguish')
        self._cmd('equip necklace of anguish')
        self._cmd('give armadyl crossbow')
        self._cmd('equip armadyl crossbow')
        self._cmd('give crystal body')
        self._cmd('equip crystal body')
        self._cmd('give crystal shield')
        self._cmd('equip crystal shield')
        self._cmd('give crystal legs')
        self._cmd('equip crystal legs')
        self._cmd('give barrows gloves')
        self._cmd('equip barrows gloves')
        self._cmd('give pegasian boots')
        self._cmd('equip pegasian boots')
        self._cmd('give archers ring (i)')
        self._cmd('equip archers ring (i)')
        self._cmd('give dragon bolts (e) 500')
        self._cmd('equip dragon bolts (e)')
        # Inventory (28 slots)
        self._cmd('give saradomin brew(4) 6')
        self._cmd('give super restore(4) 12')
        self._cmd('give bastion potion(4) 2')
        self._cmd('give stamina potion(4)')
        self._cmd('give toxic blowpipe')
        self._cmd('give kodai wand')
        self._cmd('give occult necklace')
        self._cmd("give ahrim's robe top")
        self._cmd("give ahrim's robe bottom")
        self._cmd('give blood rune 8000')
        self._cmd('give death rune 8000')
        self._cmd('tutorial skip')

        # Manual ticks + start inferno
        self._cmd('tickrate 999999')  # Manual ticks — fast training
        # Leave old instance if exists
        self._cmd('inferno leave')
        # Force leave any stale instance
        self._cmd('inferno leave')
        self._show_game = True
        # Each episode gets its own file + live.log is current episode
        # Pick challenge — auto-cycle through incomplete ones
        challenge = self._challenge
        if not challenge:
            challenge = self._pick_next_challenge()
        self._current_challenge = challenge

        self._ep_file = os.path.join(self._ep_dir, f'ep_{self.episode:04d}_{challenge}.log')
        header = f'{"="*40}\n  EPISODE {self.episode} | ATTEMPT {self.total_attempts} | {challenge.upper()}\n{"="*40}\n\n'
        try:
            with open(self._ep_file, 'w', encoding='utf-8') as f:
                f.write(header)
            with open(self._live_log, 'w', encoding='utf-8') as f:
                f.write(header)
        except: pass

        # Start challenge
        self._cmd(f'inferno challenge {challenge}')
        self._cmd('pray protect from magic')
        self._cmd('pray rigour')
        self._start_hp = 99

        # Get initial state via rl command (0 = wait, 0 ticks)
        state = self._rl_step(0, 0)
        return self._state_to_obs(state), {}

    def step(self, action):
        if self._show_game:
            aname = self.ACTION_NAMES[action] if action < len(self.ACTION_NAMES) else '?'
            line = f'\n>>> [{self.total_steps}] Agent: {aname}\n'
            try:
                if self._ep_file:
                    with open(self._ep_file, 'a', encoding='utf-8') as f:
                        f.write(line)
                with open(self._live_log, 'a', encoding='utf-8') as f:
                    f.write(line)
            except: pass
        state = self._rl_step(int(action), 4)  # 4 ticks per step for speed

        if not state:
            # Connection lost
            return np.zeros(22, dtype=np.float32), -10.0, True, False, {}

        obs = self._state_to_obs(state)
        wave = state.get('wave', 0)
        hp = state.get('hp', 0)
        died = state.get('dead', False)
        complete = state.get('complete', False)
        self.total_steps += 1

        terminated = died or complete
        max_steps = 120  # ~480 ticks = ~5 min game time. Kill or die trying.
        truncated = self.total_steps > max_steps
        damage_taken = max(0, self._start_hp - hp)

        # Reward — optimized for minimal damage + completion
        reward = 0.0
        if complete:
            # Big reward for completing, bonus for low damage
            reward = 50.0 + max(0, 50.0 - damage_taken)  # 100 for 0 damage, 50 for 50+ damage
            self._record_result(self._current_challenge, True, damage_taken)
        elif died or truncated:
            reward = -10.0
            self._record_result(self._current_challenge, False, damage_taken)
        else:
            # Per-tick: penalize damage, small survival bonus
            if hp < self.prev_hp:
                reward -= 0.5 * (self.prev_hp - hp)  # heavy penalty per HP lost
            reward += 0.02  # tiny survival reward
            # Reward killing mobs
            if state.get('mobCount', 0) < self._prev_mobs:
                reward += 5.0  # reward per mob killed

        self._prev_mobs = state.get('mobCount', 99)
        self.prev_wave = wave
        self.prev_hp = hp
        if wave > self.best_wave:
            self.best_wave = wave

        if self.render_mode == 'human':
            if terminated or truncated:
                tag = 'COMPLETE!' if complete else ('DIED' if died else 'TIMEOUT')
                print(f'  Ep{self.episode}: {tag} wave {wave} | {self.total_steps} steps | Best: {self.best_wave}')

        # Auto-flag every episode end
        if terminated or truncated:
            tag = 'complete' if complete else ('died' if died else 'timeout')
            self._auto_flag(tag, wave, damage_taken, hp)

        return obs, reward, terminated, truncated, {}

    def close(self):
        if self.ws:
            try: self.ws.close()
            except: pass

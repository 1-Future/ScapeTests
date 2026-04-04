"""
Fast Inferno Environment — uses Node.js child process instead of WebSocket.
No network latency. Same game engine. ~100x faster than WebSocket version.
"""

import gymnasium as gym
import numpy as np
import json
import os
import subprocess
from gymnasium import spaces

MOB_TYPE_MAP = {
    'Jal-Nib': 0, 'Jal-MejRah': 1, 'Jal-Ak': 2, 'Jal-ImKot': 3,
    'Jal-Xil': 4, 'Jal-Zek': 5, 'JalTok-Jad': 6, 'TzKal-Zuk': 7,
    'Yt-HurKot': 8, 'JalMejJak': 9,
    'Jal-AkRek-Xil': 10, 'Jal-AkRek-Mej': 11, 'Jal-AkRek-Ket': 12,
}

NUM_ACTIONS = 13  # +3 prayer actions: pray_mage, pray_range, pray_melee
CHALLENGES = ['full']  # Full inferno run, wave 1-69


class InfernoEnvFast(gym.Env):
    metadata = {'render_modes': ['human']}

    def __init__(self, render_mode=None, challenge=None, spectate=False):
        super().__init__()
        self.render_mode = render_mode
        self.proc = None
        self.episode = 0
        self.total_steps = 0
        self.best_wave = 0
        self.prev_wave = 0
        self.prev_hp = 99
        self._prev_mobs = 99
        self._challenge = challenge
        self._start_hp = 99
        self._spectate = spectate  # Only one worker should be True
        self._spectate_active = False  # Whether THIS episode is being spectated
        self._last_spectate_time = 0  # Timestamp of last spectated episode start
        self._spectate_interval = 30  # Seconds between spectated episodes

        self._base_dir = os.path.dirname(os.path.abspath(__file__))
        self._challenges_file = os.path.join(self._base_dir, 'challenges.json')
        self._counter_file = os.path.join(self._base_dir, 'total_attempts.txt')
        self._ep_dir = os.path.join(self._base_dir, 'episodes')
        self._live_log = os.path.join(self._base_dir, 'live.log')
        os.makedirs(self._ep_dir, exist_ok=True)

        self._game_dir = os.path.join(self._base_dir, '..', '..', 'ScapeAI')

        self.observation_space = spaces.Box(low=0, high=1, shape=(40,), dtype=np.float32)
        self.action_space = spaces.Discrete(NUM_ACTIONS)

    def _start_process(self):
        if self.proc:
            try: self.proc.kill()
            except: pass
        self.proc = subprocess.Popen(
            ['node', 'src/training-bridge.js'],
            cwd=self._game_dir,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
        )
        # Wait for ready message on stderr
        while True:
            line = self.proc.stderr.readline()
            if 'Ready' in line:
                break

    def _send(self, cmd):
        """Send JSON command, read JSON response. No network — instant."""
        try:
            if not self.proc or self.proc.poll() is not None:
                return None
            self.proc.stdin.write(json.dumps(cmd) + '\n')
            self.proc.stdin.flush()
        except (OSError, BrokenPipeError):
            return None
        # Read lines until we get valid JSON (skip startup messages)
        while True:
            try:
                line = self.proc.stdout.readline().strip()
            except (OSError, ValueError):
                return None
            if not line:
                return None
            if line.startswith('{'):
                try:
                    return json.loads(line)
                except json.JSONDecodeError:
                    continue
            # Skip non-JSON lines (startup messages)

    def _state_to_obs(self, state):
        if not state:
            return np.zeros(40, dtype=np.float32)
        obs = np.zeros(40, dtype=np.float32)
        # [0-8] Core stats
        obs[0] = state.get('hp', 0) / 99.0
        obs[1] = state.get('maxHp', 99) / 99.0
        obs[2] = state.get('pp', 0) / 99.0
        obs[3] = state.get('maxPp', 99) / 99.0
        obs[4] = state.get('wave', 0) / 69.0
        obs[5] = float(state.get('prayMage', 0))
        obs[6] = float(state.get('prayRange', 0))
        obs[7] = float(state.get('prayMelee', 0))
        obs[8] = min(state.get('mobCount', 0) / 10.0, 1.0)
        # [9-21] Mob type presence flags
        for mob_type in state.get('mobTypes', []):
            for name, idx in MOB_TYPE_MAP.items():
                if name in mob_type and idx < 13:
                    obs[9 + idx] = 1.0
        # [22-30] Top 3 threats: [style_mage, style_range, ticks_to_attack] x 3
        for i, threat in enumerate(state.get('threats', [])[:3]):
            base = 22 + i * 3
            obs[base] = 1.0 if threat.get('style') == 'magic' else 0.0
            obs[base+1] = 1.0 if threat.get('style') == 'ranged' else 0.0
            tta = threat.get('ticksToAttack')
            obs[base+2] = min((tta if tta is not None else 8) / 8.0, 1.0)
        # [31-39] Incoming projectiles: [style_mage, style_range, ticks_to_land] x 3
        for i, proj in enumerate(state.get('projectiles', [])[:3]):
            base = 31 + i * 3
            obs[base] = 1.0 if proj.get('style') == 'magic' else 0.0
            obs[base+1] = 1.0 if proj.get('style') == 'ranged' else 0.0
            ttl = proj.get('ticksToLand')
            obs[base+2] = min((ttl if ttl is not None else 3) / 3.0, 1.0)
        return obs

    def _load_challenges(self):
        try:
            with open(self._challenges_file, 'r') as f:
                return json.loads(f.read())
        except:
            return {c: {"attempts":0,"passes":0,"goodPasses":0,"bestDamage":999,"status":"incomplete"} for c in CHALLENGES}

    def _save_challenges(self, data):
        with open(self._challenges_file, 'w') as f:
            f.write(json.dumps(data, indent=2))

    def _pick_next_challenge(self):
        data = self._load_challenges()
        for c in CHALLENGES:
            if data.get(c, {}).get('status') != 'complete':
                return c
        return 'wave35'

    def _record_result(self, challenge, passed, damage_taken):
        """Record result — DummyVecEnv is single-threaded, no locking needed."""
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
            if c['goodPasses'] >= 3:
                c['status'] = 'complete'
        import time as _time
        tmp = self._challenges_file + '.tmp'
        with open(tmp, 'w') as f:
            f.write(json.dumps(data, indent=2))
        for _ in range(5):
            try:
                os.replace(tmp, self._challenges_file)
                break
            except PermissionError:
                _time.sleep(0.01)
        # Increment lifetime counter
        self._increment_lifetime()

    def _increment_lifetime(self):
        """Increment the all-time lifetime attempt counter."""
        path = os.path.join(self._base_dir, 'lifetime_attempts.txt')
        try:
            count = int(open(path).read().strip()) + 1 if os.path.exists(path) else 1
            with open(path, 'w') as f:
                f.write(str(count))
        except: pass

    def _get_total_attempts(self):
        """Derive total from challenges.json — single source of truth, no separate counter to drift."""
        try:
            data = self._load_challenges()
            return sum(c.get('attempts', 0) for c in data.values())
        except:
            return self.episode

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.episode += 1
        self.total_steps = 0
        self.prev_wave = 0
        self.prev_hp = 99
        self._prev_mobs = 99
        self._start_hp = 99

        # Cache total attempts once per reset (not every step)
        self._cached_total = self._get_total_attempts()

        challenge = self._challenge or self._pick_next_challenge()
        self._current_challenge = challenge

        # Start or restart the game process
        if not self.proc or self.proc.poll() is not None:
            self._start_process()

        state = self._send({'type': 'reset', 'challenge': challenge})
        if not state or state.get('type') == 'error':
            self._start_process()
            state = self._send({'type': 'reset', 'challenge': challenge})

        if self.render_mode == 'human' and self.episode % 10 == 0:
            print(f'  Ep {self.episode} | Challenge: {challenge} | Total: {self._cached_total}')

        # Spectate one episode every N seconds (gives viewer time to play it back)
        if self._spectate:
            import time as _time
            now = _time.time()
            if now - self._last_spectate_time >= self._spectate_interval:
                self._spectate_active = True
                self._last_spectate_time = now
                import random, string
                self._replay_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
                try:
                    with open(self._live_log, 'w') as f:
                        f.write(f'EPISODE {self.episode} | ATTEMPT {self._cached_total} | {self._current_challenge.upper()} | ID {self._replay_id}\n')
                except: pass
            else:
                self._spectate_active = False

        return self._state_to_obs(state), {}

    def step(self, action):
        cmd = {'type': 'step', 'action': int(action), 'ticks': 1}  # 1 tick for prayer switching
        if self._spectate_active:
            cmd['spectate'] = True
        state = self._send(cmd)

        if not state or state.get('type') == 'error':
            return np.zeros(40, dtype=np.float32), -10.0, True, False, {}

        obs = self._state_to_obs(state)
        wave = state.get('wave', 0)
        hp = state.get('hp', 0)
        died = state.get('dead', False)
        complete = state.get('complete', False)
        self.total_steps += 1
        damage_taken = max(0, self._start_hp - hp)

        terminated = died or complete
        max_steps = 6000  # ~6000 ticks = ~60 min game time (full inferno)
        truncated = self.total_steps > max_steps

        reward = 0.0
        if complete:
            reward = 100.0 + max(0, 50.0 - damage_taken)
            self._record_result(self._current_challenge, True, damage_taken)
        elif died or truncated:
            reward = -5.0 - (10.0 if wave <= 3 else 0)  # Extra penalty for dying on easy waves
            self._record_result(self._current_challenge, False, damage_taken)
        else:
            pp = state.get('pp', 0)
            mobs = state.get('mobCount', 0)

            # Damage penalty
            if hp < self.prev_hp:
                reward -= 1.5 * (self.prev_hp - hp)

            # Survival bonus
            reward += 0.02

            # Wave progression — big reward
            if wave > self.prev_wave:
                reward += 15.0 * wave

            # Mob kill reward — nibblers worth more (save pillars!)
            if mobs < self._prev_mobs:
                kills = self._prev_mobs - mobs
                nib_count = state.get('nibCount', 0)
                prev_nib = getattr(self, '_prev_nibs', 99)
                nib_kills = max(0, prev_nib - nib_count)
                reward += 2.0 * kills + 3.0 * nib_kills  # Bonus for killing nibblers

            # Pillar preservation — penalty when pillars lose HP
            pillar_hp = state.get('pillarHp', 765)
            prev_pillar = getattr(self, '_prev_pillar_hp', 765)
            if pillar_hp < prev_pillar:
                reward -= 0.5 * (prev_pillar - pillar_hp)  # Pillars taking damage = bad

            # Prayer management
            if pp <= 0:
                reward -= 1.0  # Strong penalty — drink restore!
            elif pp < 20:
                reward -= 0.2  # Warning — getting low

            # Correct prayer on projectile land
            for proj in state.get('projectiles', []):
                if proj.get('ticksToLand', 99) <= 1:
                    style = proj.get('style', '')
                    if (style == 'magic' and state.get('prayMage')) or \
                       (style == 'ranged' and state.get('prayRange')) or \
                       (style == 'melee' and state.get('prayMelee')):
                        reward += 1.0

        self._prev_nibs = state.get('nibCount', 99)
        self._prev_pillar_hp = state.get('pillarHp', 765)
        self._prev_mobs = state.get('mobCount', 99)
        self.prev_wave = wave
        self.prev_hp = hp
        if wave > self.best_wave:
            self.best_wave = wave

        if self.render_mode == 'human' and (terminated or truncated):
            tag = 'COMPLETE!' if complete else ('DIED' if died else 'TIMEOUT')
            print(f'  Ep{self.episode}: {tag} wave {wave} | {self.total_steps} steps | dmg:{damage_taken} | Best: {self.best_wave}')

        # Append spectate data for live viewer (viewer reads new lines at human pace)
        if self._spectate_active and state.get('spectate'):
            try:
                action_names = ['wait','brew','restore','N','S','E','W','target','blowpipe','crossbow','pray_mage','pray_range','pray_melee']
                act_name = action_names[int(action)] if int(action) < len(action_names) else str(action)
                with open(self._live_log, 'a') as f:
                    f.write(f'>>> [{int(action)}] Agent: {act_name}\n')
                    f.write(state['spectate'] + '\n')
            except: pass

        # Auto-flag every episode end
        if terminated or truncated:
            tag = 'complete' if complete else ('died' if died else 'timeout')
            self._auto_flag(tag, wave, damage_taken, hp)
            # Save spectated episode replay for later analysis
            if self._spectate_active and hasattr(self, '_replay_id'):
                try:
                    replay_dir = os.path.join(self._base_dir, 'replays')
                    os.makedirs(replay_dir, exist_ok=True)
                    import shutil
                    shutil.copy2(self._live_log, os.path.join(replay_dir, f'{self._replay_id}.log'))
                except: pass

        return obs, reward, terminated, truncated, {}

    def _auto_flag(self, status, wave, damage_taken, hp):
        flag_dir = os.path.join(self._base_dir, 'flags')
        os.makedirs(flag_dir, exist_ok=True)
        flag = {
            'timestamp': __import__('datetime').datetime.now().isoformat(),
            'episode': self.episode,
            'challenge': self._current_challenge,
            'status': status,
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

        # Write episode end to live.log only if this is the spectated episode
        if self._spectate_active:
            import datetime
            tag = status.upper()
            ts = datetime.datetime.now().strftime('%H:%M:%S')
            line = f'[{ts}] {tag} | wave {wave} | dmg:{damage_taken} hp:{hp} | {self.total_steps} steps\n'
            try:
                with open(self._live_log, 'a') as f:
                    f.write(line)
            except: pass

    def close(self):
        if self.proc:
            try: self.proc.kill()
            except: pass

"""
Train an RL agent to beat the Inferno.
PPO + tiny neural net. Runs locally, no API costs.

Usage:
  Fast (no server needed): python -u inferno-rl/train.py --fast
  WebSocket (needs server): python -u inferno-rl/train.py
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

USE_SLOW = '--slow' in sys.argv  # WebSocket mode (needs server running)

if USE_SLOW:
    from env import InfernoEnv as EnvClass
else:
    from env_fast import InfernoEnvFast as EnvClass  # Fast bridge (default)

from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback


class ProgressCallback(BaseCallback):
    def __init__(self):
        super().__init__()
        self.ep_count = 0
        self.best_wave = 0
        self.start = time.time()

    def _on_step(self) -> bool:
        if self.locals.get('dones') is not None:
            for done in self.locals['dones']:
                if done:
                    self.ep_count += 1
                    env = self.training_env.envs[0]
                    if hasattr(env, 'best_wave') and env.best_wave > self.best_wave:
                        self.best_wave = env.best_wave
                        print(f'  * NEW BEST: Wave {self.best_wave}/69 (ep {self.ep_count})')
                    if self.ep_count % 5 == 0:
                        elapsed = time.time() - self.start
                        print(f'  Ep {self.ep_count} | Best: wave {self.best_wave} | {elapsed:.0f}s')
        return True


def main():
    print('=== Inferno RL Training ===')
    print('Agent learns to beat the Inferno from scratch')
    print()

    env = EnvClass(render_mode='human', spectate=True) if not USE_SLOW else EnvClass(render_mode='human')
    mode = 'WebSocket (slow)' if USE_SLOW else 'FAST (child process)'
    print(f'Mode: {mode}')

    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inferno_agent.zip')

    if os.path.exists(model_path):
        print(f'Resuming from {model_path}')
        model = PPO.load(model_path, env=env)
    else:
        print('Fresh start - agent knows nothing')
        model = PPO(
            'MlpPolicy', env,
            verbose=0,
            learning_rate=3e-4,
            n_steps=128,     # small buffer = faster updates
            batch_size=32,
            n_epochs=4,
            gamma=0.99,
            gae_lambda=0.95,
            clip_range=0.2,
            ent_coef=0.05,   # high exploration early on
        )

    print('Training... (Ctrl+C to stop and save)\n')

    try:
        model.learn(total_timesteps=100_000, callback=ProgressCallback())
    except KeyboardInterrupt:
        print('\nStopping...')

    model.save(model_path)
    print(f'\nSaved to {model_path}')
    env.close()


if __name__ == '__main__':
    main()

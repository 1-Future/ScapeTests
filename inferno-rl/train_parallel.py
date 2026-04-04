"""
Parallel RL training — 8 environments running simultaneously.
Each spawns its own Node.js bridge process. No server needed.

Usage: python -u inferno-rl/train_parallel.py
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from stable_baselines3 import PPO
from stable_baselines3.common.vec_env import DummyVecEnv
from stable_baselines3.common.callbacks import BaseCallback
from env_fast import InfernoEnvFast

NUM_ENVS = 8  # 8 parallel bridges — DummyVecEnv (same process, no fork issues)


def make_env(rank):
    def _init():
        # Worker 0 generates spectate data for the live viewer
        return InfernoEnvFast(render_mode=None, spectate=(rank == 0))
    return _init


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
                    if self.ep_count % 50 == 0:
                        elapsed = time.time() - self.start
                        eps_per_sec = self.ep_count / elapsed
                        print(f'  Ep {self.ep_count} | {eps_per_sec:.1f} ep/s | {elapsed:.0f}s')
        return True


def main():
    print(f'=== Parallel Inferno RL Training ({NUM_ENVS} workers) ===')
    print()

    # Create parallel environments (DummyVecEnv — same process, each gets own Node.js bridge)
    env = DummyVecEnv([make_env(i) for i in range(NUM_ENVS)])

    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inferno_agent.zip')

    if os.path.exists(model_path):
        print(f'Resuming from {model_path}')
        model = PPO.load(model_path, env=env)
    else:
        print('Fresh start')
        model = PPO(
            'MlpPolicy', env,
            verbose=0,
            learning_rate=3e-4,
            n_steps=128,
            batch_size=64,
            n_epochs=4,
            gamma=0.99,
            gae_lambda=0.95,
            clip_range=0.2,
            ent_coef=0.05,
        )

    print(f'Training 50M timesteps across {NUM_ENVS} workers...\n')

    try:
        model.learn(total_timesteps=50_000_000, callback=ProgressCallback())
    except KeyboardInterrupt:
        print('\nStopping...')

    model.save(model_path)
    print(f'\nSaved to {model_path}')
    env.close()


if __name__ == '__main__':
    main()

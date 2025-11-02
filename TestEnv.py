from typing import Any

import gymnasium as gym
import numpy as np


class TestEnv(gym.Env):
    def __init__(self):
        self.action_space = gym.spaces.Discrete(15)
        self.observation_space = gym.spaces.Box(low=0.0, high=1.0, dtype=np.float32, shape=(128, 116, 6))
        self._obs = np.ndarray(self.observation_space.shape, order="C", dtype=np.float32)
        self._obs.fill(0.0)


    def reset(self, *, seed: int | None = None, options: dict[str, Any] | None = None) -> tuple[np.ndarray, dict[str, Any]]:
        super().reset(seed=seed, options=options)

        return self._obs, {}

    def step(
        self,
        action: int | np.integer,
    ) -> tuple[np.ndarray, float, bool, bool, dict[str, Any]]:

        return self._obs, 1, False, False, {}

    def render(self) -> gym.core.RenderFrame | list[gym.core.RenderFrame] | None:
        pass
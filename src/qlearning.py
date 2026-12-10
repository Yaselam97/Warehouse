"""Tabular Q-learning with epsilon-greedy exploration and decay schedules."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

import numpy as np

from src.env import WarehouseEnv


# ---------------------------------------------------------------------- #
# Epsilon schedules
# ---------------------------------------------------------------------- #
class EpsilonSchedule(ABC):
    """Maps an episode index to an exploration rate epsilon."""

    @abstractmethod
    def __call__(self, episode: int) -> float:
        """Return epsilon for the given (0-based) episode index."""


class LinearDecay(EpsilonSchedule):
    """Linear decay from ``start`` to ``end`` over ``decay_episodes``, then constant."""

    def __init__(self, start: float, end: float, decay_episodes: int) -> None:
        """Store and validate parameters (``0 <= end <= start <= 1``, ``decay_episodes > 0``)."""
        # TODO
        raise NotImplementedError

    def __call__(self, episode: int) -> float:
        """``max(end, start - (start - end) * episode / decay_episodes)``."""
        # TODO
        raise NotImplementedError


class ExponentialDecay(EpsilonSchedule):
    """Exponential decay ``max(end, start * decay_rate ** episode)``."""

    def __init__(self, start: float, end: float, decay_rate: float) -> None:
        """Store and validate parameters (``0 < decay_rate < 1``)."""
        # TODO
        raise NotImplementedError

    def __call__(self, episode: int) -> float:
        """Return the decayed epsilon, clipped from below at ``end``."""
        # TODO
        raise NotImplementedError


def make_schedule(name: str, params: dict[str, Any]) -> EpsilonSchedule:
    """Build a schedule by name (``"linear"`` or ``"exponential"``) from config params.

    Must raise ``ValueError`` for unknown names.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------- #
# Agent
# ---------------------------------------------------------------------- #
@dataclass
class TrainingLog:
    """Per-episode statistics collected during training."""

    returns: list[float] = field(default_factory=list)
    lengths: list[int] = field(default_factory=list)
    delivered: list[bool] = field(default_factory=list)
    hazard_entries: list[int] = field(default_factory=list)
    epsilons: list[float] = field(default_factory=list)


class GreedyPolicy:
    """Frozen greedy policy derived from a Q-table (used for evaluation)."""

    def __init__(self, q_table: np.ndarray) -> None:
        """Store a copy of ``q_table`` of shape ``(n_states, n_actions)``."""
        # TODO
        raise NotImplementedError

    def act(self, state: int) -> int:
        """Return ``argmax_a Q[state, a]`` (ties broken deterministically, e.g. lowest index)."""
        # TODO
        raise NotImplementedError


class QLearningAgent:
    """Tabular Q-learning agent with epsilon-greedy behaviour policy."""

    def __init__(
        self,
        n_states: int,
        n_actions: int,
        alpha: float,
        gamma: float,
        schedule: EpsilonSchedule,
        seed: int | None = None,
    ) -> None:
        """Initialise the Q-table (zeros, shape ``(n_states, n_actions)``) and a seeded RNG."""
        # TODO
        raise NotImplementedError

    def select_action(self, state: int, epsilon: float) -> int:
        """Epsilon-greedy: random action with prob ``epsilon``, else greedy (random tie-break)."""
        # TODO
        raise NotImplementedError

    def update(
        self,
        state: int,
        action: int,
        reward: float,
        next_state: int,
        terminated: bool,
    ) -> float:
        """Apply one Q-learning update and return the TD error.

        ``target = r`` if ``terminated`` else ``r + gamma * max_a' Q[s', a']``
        ``Q[s, a] += alpha * (target - Q[s, a])``

        Note: on truncation (time limit) the target must still bootstrap.
        """
        # TODO
        raise NotImplementedError

    def train(self, env: WarehouseEnv, n_episodes: int, seed: int) -> TrainingLog:
        """Run ``n_episodes`` of Q-learning on ``env`` and return the training log.

        Episode ``i`` must use ``env.reset(seed=seed * n_episodes + i)`` (or an
        equivalent deterministic scheme) so runs are reproducible.
        """
        # TODO
        raise NotImplementedError

    def greedy_policy(self) -> GreedyPolicy:
        """Return a frozen greedy policy built from the current Q-table."""
        # TODO
        raise NotImplementedError

    def save(self, path: str) -> None:
        """Save the Q-table to ``path`` (``.npy``)."""
        # TODO
        raise NotImplementedError

    @staticmethod
    def load_q_table(path: str) -> np.ndarray:
        """Load a Q-table previously written by :meth:`save`."""
        # TODO
        raise NotImplementedError

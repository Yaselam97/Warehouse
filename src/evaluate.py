"""Evaluation of frozen policies on matched held-out random seeds.

Every method (Q-learning variants, random, shortest path) is evaluated on
exactly the same list of seeds, so differences come from the policy and
not from the slip noise realisation.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from src.baselines import Policy
from src.env import WarehouseEnv


@dataclass
class EvalResult:
    """Aggregate and per-episode metrics for one policy."""

    delivery_rate: float          # fraction of episodes that reached the goal
    mean_steps: float             # mean episode length
    std_steps: float
    mean_hazard_entries: float    # mean number of hazard cells entered per episode
    mean_return: float
    steps: np.ndarray             # shape (n_episodes,)
    hazard_entries: np.ndarray    # shape (n_episodes,)
    delivered: np.ndarray         # shape (n_episodes,), bool


def make_eval_seeds(n_episodes: int, seed_offset: int) -> list[int]:
    """Return the held-out evaluation seeds ``[seed_offset, ..., seed_offset + n_episodes - 1]``.

    ``seed_offset`` must be chosen so these seeds never overlap the
    seeds used during training.
    """
    # TODO
    raise NotImplementedError


def run_episode(env: WarehouseEnv, policy: Policy, seed: int) -> tuple[float, int, int, bool]:
    """Roll out one episode with a frozen policy (no learning, no exploration).

    Returns:
        ``(episode_return, n_steps, hazard_entries, delivered)``.
    """
    # TODO
    raise NotImplementedError


def evaluate_policy(env: WarehouseEnv, policy: Policy, seeds: list[int]) -> EvalResult:
    """Evaluate ``policy`` on one episode per seed and aggregate the metrics."""
    # TODO
    raise NotImplementedError

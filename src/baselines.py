"""Baseline policies: uniform random and deterministic BFS shortest path."""

from __future__ import annotations

from typing import Protocol

import numpy as np

from src.env import WarehouseEnv


class Policy(Protocol):
    """Anything that maps a state to an action. Implemented by all methods."""

    def act(self, state: int) -> int:
        """Return the action to take in ``state``."""
        ...


class RandomPolicy:
    """Selects actions uniformly at random (lower-bound baseline)."""

    def __init__(self, n_actions: int, seed: int | None = None) -> None:
        """Store the number of actions and create a seeded ``np.random.Generator``."""
        # TODO
        raise NotImplementedError

    def act(self, state: int) -> int:
        """Return a uniformly random action, ignoring ``state``."""
        # TODO
        raise NotImplementedError


class ShortestPathPolicy:
    """Deterministic policy following the BFS shortest path to the goal.

    Plans on the deterministic (slip-free) grid. Because slips can push the
    agent off the planned path, the policy is defined for *every* walkable
    state: at each state it picks the action that moves to a neighbour with
    the smallest BFS distance to the goal.
    """

    def __init__(self, env: WarehouseEnv, avoid_hazards: bool = True) -> None:
        """Run BFS from the goal and precompute an action for every state.

        Args:
            env: Environment providing the layout.
            avoid_hazards: If true, hazard cells are treated as blocked
                during BFS (falls back to allowing them if no path exists).
        """
        # TODO: call compute_distances and build self.action_table.
        raise NotImplementedError

    def compute_distances(self) -> np.ndarray:
        """BFS from the goal over walkable cells.

        Returns:
            Array of shape ``(n_states,)`` with the shortest number of steps
            to the goal, or ``np.inf`` for unreachable/blocked states.
        """
        # TODO
        raise NotImplementedError

    def act(self, state: int) -> int:
        """Return the precomputed shortest-path action for ``state``."""
        # TODO
        raise NotImplementedError

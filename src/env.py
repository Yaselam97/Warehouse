"""Stochastic warehouse grid-world environment.

The agent moves in an ``H x W`` grid containing shelves (impassable),
hazard cells (passable, penalised), a start cell and a goal cell. With
probability ``slip_prob`` the intended action is replaced by a random
perpendicular action ("slip").

States are encoded as integers ``row * width + col`` so the environment
plugs directly into a tabular Q-table of shape ``(n_states, n_actions)``.
"""

from __future__ import annotations

from enum import IntEnum
from typing import Any

import numpy as np

Position = tuple[int, int]  # (row, col)


class Action(IntEnum):
    """Discrete action space."""

    UP = 0
    RIGHT = 1
    DOWN = 2
    LEFT = 3


# (d_row, d_col) displacement for each action.
ACTION_DELTAS: dict[Action, Position] = {
    Action.UP: (-1, 0),
    Action.RIGHT: (0, 1),
    Action.DOWN: (1, 0),
    Action.LEFT: (0, -1),
}


class WarehouseEnv:
    """Grid-world warehouse with slip transitions.

    Step semantics (to be implemented):
        * Moving into a shelf or outside the grid leaves the agent in place.
        * Reaching the goal terminates the episode (``terminated=True``).
        * Entering a hazard gives ``rewards["hazard"]`` and terminates the
          episode only if ``hazard_terminal`` is true.
        * Every step costs ``rewards["step"]``.
        * After ``max_steps`` steps the episode is truncated
          (``truncated=True``).
    """

    def __init__(
        self,
        width: int,
        height: int,
        start: Position,
        goal: Position,
        shelves: list[Position],
        hazards: list[Position],
        slip_prob: float,
        rewards: dict[str, float],
        max_steps: int,
        hazard_terminal: bool = False,
    ) -> None:
        """Store the layout and validate it.

        Must check that start/goal/shelves/hazards are inside the grid, that
        start and goal are not shelves, and that ``0 <= slip_prob <= 1``.
        Initialises ``self.rng`` (``np.random.Generator``) and episode state.
        """
        # TODO: store parameters, validate the layout, initialise state.
        raise NotImplementedError

    @classmethod
    def from_config(cls, cfg: dict[str, Any]) -> WarehouseEnv:
        """Build an environment from the full config dict (``env`` + ``rewards`` sections)."""
        # TODO: map YAML lists to tuples and call the constructor.
        raise NotImplementedError

    # ------------------------------------------------------------------ #
    # State encoding
    # ------------------------------------------------------------------ #
    @property
    def n_states(self) -> int:
        """Total number of discrete states (``width * height``)."""
        # TODO
        raise NotImplementedError

    @property
    def n_actions(self) -> int:
        """Number of discrete actions (``len(Action)``)."""
        # TODO
        raise NotImplementedError

    def pos_to_state(self, pos: Position) -> int:
        """Encode a ``(row, col)`` position as an integer state index."""
        # TODO
        raise NotImplementedError

    def state_to_pos(self, state: int) -> Position:
        """Decode an integer state index back to ``(row, col)``."""
        # TODO
        raise NotImplementedError

    # ------------------------------------------------------------------ #
    # Core API
    # ------------------------------------------------------------------ #
    def reset(self, seed: int | None = None) -> int:
        """Start a new episode and return the initial state.

        If ``seed`` is given, re-seed ``self.rng`` so the whole episode
        (including slips) is reproducible. Resets the step counter and
        places the agent on the start cell.
        """
        # TODO
        raise NotImplementedError

    def step(self, action: int) -> tuple[int, float, bool, bool, dict[str, Any]]:
        """Apply ``action`` and advance the environment by one step.

        Returns:
            ``(next_state, reward, terminated, truncated, info)`` where
            ``info`` contains at least ``"slipped"`` (bool),
            ``"hazard"`` (bool, entered a hazard this step) and
            ``"delivered"`` (bool, reached the goal).
        """
        # TODO: sample effective action, move, compute reward and flags.
        raise NotImplementedError

    def is_terminal(self, state: int) -> bool:
        """Return True if ``state`` is terminal (goal, or hazard when ``hazard_terminal``)."""
        # TODO
        raise NotImplementedError

    def render_ascii(self) -> str:
        """Return a text rendering of the grid with the agent position.

        Suggested legend: ``A`` agent, ``S`` start, ``G`` goal,
        ``#`` shelf, ``X`` hazard, ``.`` free cell.
        """
        # TODO
        raise NotImplementedError

    # ------------------------------------------------------------------ #
    # Helpers
    # ------------------------------------------------------------------ #
    def is_walkable(self, pos: Position) -> bool:
        """Return True if ``pos`` is inside the grid and not a shelf."""
        # TODO
        raise NotImplementedError

    def _sample_effective_action(self, action: Action) -> tuple[Action, bool]:
        """Apply slip noise.

        With probability ``slip_prob`` return one of the two perpendicular
        actions (uniformly), otherwise return ``action`` unchanged.

        Returns:
            ``(effective_action, slipped)``.
        """
        # TODO
        raise NotImplementedError

    def _move(self, pos: Position, action: Action) -> Position:
        """Deterministic transition: next position, or ``pos`` if blocked."""
        # TODO
        raise NotImplementedError

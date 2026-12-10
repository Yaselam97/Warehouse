"""Unit tests for WarehouseEnv. Stubs only: implement alongside src/env.py.

Run with ``python -m pytest`` from the repository root.
"""

from __future__ import annotations

import pytest

TODO = "TODO: implement once WarehouseEnv is available"


# --- Walls / shelves ---------------------------------------------------- #
def test_move_into_shelf_keeps_position() -> None:
    """With slip_prob=0, moving into a shelf leaves the agent in place."""
    pytest.skip(TODO)


def test_move_outside_grid_keeps_position() -> None:
    """With slip_prob=0, moving off the grid edge leaves the agent in place."""
    pytest.skip(TODO)


# --- Slip --------------------------------------------------------------- #
def test_no_slip_is_deterministic() -> None:
    """With slip_prob=0, the effective action always equals the intended one."""
    pytest.skip(TODO)


def test_slip_frequency_matches_probability() -> None:
    """Over many steps, the empirical slip rate is close to slip_prob."""
    pytest.skip(TODO)


def test_slip_is_perpendicular() -> None:
    """A slipped action is always perpendicular to the intended action."""
    pytest.skip(TODO)


def test_same_seed_same_trajectory() -> None:
    """reset(seed) with the same seed and actions reproduces the trajectory exactly."""
    pytest.skip(TODO)


# --- Terminal / truncation ---------------------------------------------- #
def test_reaching_goal_terminates() -> None:
    """Stepping onto the goal returns terminated=True and the goal reward."""
    pytest.skip(TODO)


def test_hazard_terminal_flag() -> None:
    """Hazards terminate the episode only when hazard_terminal=True."""
    pytest.skip(TODO)


def test_max_steps_truncates() -> None:
    """After max_steps steps without reaching the goal, truncated=True."""
    pytest.skip(TODO)

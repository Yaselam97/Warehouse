"""Plotting utilities (matplotlib only). All functions save a figure to ``out_path``."""

from __future__ import annotations

from pathlib import Path

import numpy as np

from src.baselines import Policy
from src.env import WarehouseEnv
from src.evaluate import EvalResult
from src.qlearning import TrainingLog


def moving_average(values: np.ndarray, window: int) -> np.ndarray:
    """Return the trailing moving average of ``values`` with the given window size."""
    # TODO
    raise NotImplementedError


def plot_learning_curves(
    logs: dict[str, list[TrainingLog]],
    out_path: str | Path,
    metric: str = "returns",
    window: int = 50,
) -> None:
    """Plot smoothed learning curves, one line per method.

    ``logs`` maps a method name (e.g. ``"linear"``) to one ``TrainingLog``
    per training seed. Plot the mean across seeds with a shaded band
    (e.g. +/- one standard deviation or a 95% CI). ``metric`` is any
    list field of ``TrainingLog``.
    """
    # TODO
    raise NotImplementedError


def plot_eval_bars(
    results: dict[str, list[EvalResult]],
    out_path: str | Path,
) -> None:
    """Bar charts comparing methods on delivery rate, mean steps and hazard entries.

    ``results`` maps a method name to one ``EvalResult`` per training seed
    (a single entry for seed-independent baselines). Show mean and error bars.
    """
    # TODO
    raise NotImplementedError


def plot_action_map(
    env: WarehouseEnv,
    policy: Policy,
    out_path: str | Path,
    title: str | None = None,
) -> None:
    """Draw the grid with an arrow per walkable cell showing the policy's action.

    Shelves, hazards, start and goal must be visually distinguishable.
    """
    # TODO
    raise NotImplementedError

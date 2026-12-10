"""Train tabular Q-learning for every epsilon schedule and every seed.

Usage:
    python -m experiments.train --config configs/default.yaml

Outputs (under ``<results_dir>/``):
    qtables/<schedule>_seed<k>.npy   learned Q-tables
    logs/<schedule>_seed<k>.npz      per-episode training logs
    figures/learning_curves.png      learning curves across seeds
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from src.qlearning import TrainingLog


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments: ``--config`` (default ``configs/default.yaml``) and optional ``--out-dir``."""
    # TODO
    raise NotImplementedError


def train_one(cfg: dict[str, Any], schedule_name: str, seed: int, out_dir: Path) -> TrainingLog:
    """Train one agent with the given schedule and seed, save its Q-table and log, and return the log."""
    # TODO
    raise NotImplementedError


def main() -> None:
    """Load the config, loop over schedules x seeds calling :func:`train_one`, then plot learning curves."""
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    main()

"""Evaluate all methods on matched held-out seeds.

Methods: Q-learning (one per epsilon schedule, one frozen policy per
training seed), RandomPolicy and ShortestPathPolicy.

Usage:
    python -m experiments.run_eval --config configs/default.yaml

Outputs (under ``<results_dir>/``):
    eval/summary.csv              one row per method x training seed
    figures/eval_bars.png         comparison bar charts
    figures/action_map_<m>.png    greedy action map per method
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from src.evaluate import EvalResult


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments: ``--config`` and optional ``--results-dir``."""
    # TODO
    raise NotImplementedError


def evaluate_all(cfg: dict[str, Any], results_dir: Path) -> dict[str, list[EvalResult]]:
    """Load saved Q-tables, build baselines, and evaluate every method on the same seeds.

    Returns a mapping ``method name -> list of EvalResult`` (one per
    training seed for Q-learning methods).
    """
    # TODO
    raise NotImplementedError


def save_summary(results: dict[str, list[EvalResult]], out_path: Path) -> None:
    """Write aggregate metrics to a CSV file (standard library ``csv`` only)."""
    # TODO
    raise NotImplementedError


def main() -> None:
    """Load config, run :func:`evaluate_all`, save the summary and produce evaluation plots."""
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    main()

"""Warehouse: tabular Q-learning in a stochastic warehouse grid world."""

from __future__ import annotations

from pathlib import Path
from typing import Any

__all__ = ["load_config"]
__version__ = "0.1.0"


def load_config(path: str | Path) -> dict[str, Any]:
    """Load a YAML experiment configuration file.

    Args:
        path: Path to a YAML file such as ``configs/default.yaml``.

    Returns:
        The parsed configuration as a nested dictionary.

    Must raise ``FileNotFoundError`` if the file does not exist and should
    validate that the top-level sections (``env``, ``rewards``, ``agent``,
    ``epsilon``, ``training``, ``evaluation``) are present.
    """
    # TODO: implement with yaml.safe_load and basic section validation.
    raise NotImplementedError

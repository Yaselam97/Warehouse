<div align="center">

# Warehouse

**Tabular reinforcement learning for stochastic warehouse navigation**

[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Code style: PEP 8](https://img.shields.io/badge/code%20style-PEP%208-informational.svg)](https://peps.python.org/pep-0008/)
[![Status](https://img.shields.io/badge/status-in%20development-orange.svg)](#roadmap)

[Overview](#overview) •
[Installation](#installation) •
[Quick Start](#quick-start) •
[Configuration](#configuration) •
[Methodology](#methodology) •
[Results](#results) •
[Team](#team)

<br>

<img src="assets/demo.gif" alt="Agent navigating the warehouse grid" width="560">

<sub>🟦 start · 🟩 goal · 🟫 shelf · 🟥 hazard · 🟡 agent — the agent <i>slips</i> at step 5 and re-plans.<br>
Illustrative preview of the <code>configs/default.yaml</code> layout, not output of the code yet.</sub>

</div>

---

## Overview

**Warehouse** studies how a tabular Q-learning agent learns to navigate a
warehouse floor under stochastic dynamics. An agent moves in a `W × H` grid
populated with shelves, hazard cells, a start position and a delivery goal.
Each action may *slip* to a perpendicular direction with a configurable
probability, so the agent must learn policies that are robust to uncertainty.

The project compares:

| Method | Type | Description |
|---|---|---|
| **Q-learning (linear ε)** | Learned | ε-greedy exploration with linear decay |
| **Q-learning (exponential ε)** | Learned | ε-greedy exploration with exponential decay |
| **Random** | Baseline | Uniform random actions (lower bound) |
| **Shortest path (BFS)** | Baseline | Deterministic BFS plan, unaware of slip |

All policies are **frozen** after training and evaluated on the **same
held-out random seeds**, so differences in performance reflect the policy and
not the noise realisation.

### Key Features

- **Lightweight** — pure Python + NumPy, no RL framework dependencies.
- **Reproducible** — every run is fully determined by the YAML config and seeds.
- **Fair evaluation** — matched held-out seeds across all methods.
- **Interpretable** — learning curves, comparison bar charts and per-cell action maps.

## Project Structure

```text
Warehouse/
├── configs/
│   └── default.yaml        # Environment, agent and experiment parameters
├── src/
│   ├── env.py              # WarehouseEnv: grid world with slip transitions
│   ├── qlearning.py        # QLearningAgent and epsilon decay schedules
│   ├── baselines.py        # RandomPolicy and ShortestPathPolicy (BFS)
│   ├── evaluate.py         # Frozen-policy evaluation on held-out seeds
│   └── plots.py            # Learning curves, evaluation charts, action maps
├── experiments/
│   ├── train.py            # CLI: train Q-learning across schedules and seeds
│   └── run_eval.py         # CLI: evaluate all methods
├── assets/                 # README images and animations
├── tests/                  # Unit tests (pytest)
├── results/                # Generated outputs (git-ignored)
└── report/                 # Written project report
```

## Installation

**Requirements:** Python 3.10 or newer.

```bash
git clone https://github.com/Yaselam97/Warehouse.git
cd Warehouse
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Quick Start

> **Note:** the codebase is currently a skeleton. The commands below describe
> the intended workflow and will work once the modules are implemented.

**1. Train** Q-learning agents for every epsilon schedule and seed:

```bash
python -m experiments.train --config configs/default.yaml
```

**2. Evaluate** all methods on matched held-out seeds:

```bash
python -m experiments.run_eval --config configs/default.yaml
```

**3. Run the test suite:**

```bash
python -m pytest
```

Outputs are written to `results/`:

| Path | Content |
|---|---|
| `results/qtables/` | Learned Q-tables (`.npy`) |
| `results/logs/` | Per-episode training logs |
| `results/eval/summary.csv` | Aggregate evaluation metrics |
| `results/figures/` | Learning curves, bar charts, action maps |

## Configuration

All experiment parameters live in [`configs/default.yaml`](configs/default.yaml).
Copy it to create new experiment variants rather than editing it in place.

| Section | Parameters |
|---|---|
| `env` | `width`, `height`, `start`, `goal`, `shelves`, `hazards`, `hazard_terminal`, `slip_prob`, `max_steps` |
| `rewards` | `step`, `goal`, `hazard` |
| `agent` | `gamma` (discount), `alpha` (learning rate) |
| `epsilon` | `linear` and `exponential` schedule parameters |
| `training` | `n_episodes`, `seeds` |
| `evaluation` | `n_eval_episodes`, `seed_offset` |

## Methodology

**Environment.** States are grid cells encoded as integers; the action space is
`{UP, RIGHT, DOWN, LEFT}`. With probability `slip_prob` the intended action is
replaced by one of the two perpendicular actions. Moves into shelves or off
the grid leave the agent in place.

**Learning.** Tabular Q-learning with the update

$$
Q(s,a) \leftarrow Q(s,a) + \alpha \left[ r + \gamma \max_{a'} Q(s',a') - Q(s,a) \right]
$$

and an ε-greedy behaviour policy whose ε follows either a linear or an
exponential decay schedule.

**Evaluation.** Each frozen policy is rolled out on `n_eval_episodes` held-out
seeds, disjoint from training seeds and identical across methods. Reported
metrics:

- **Delivery rate** — fraction of episodes reaching the goal
- **Steps to delivery** — mean and standard deviation of episode length
- **Hazard entries** — mean number of hazard cells entered per episode

## Results

_To be completed after experiments are run._

<!--
| Method | Delivery rate ↑ | Steps ↓ | Hazard entries ↓ |
|---|---|---|---|
| Q-learning (linear ε) | – | – | – |
| Q-learning (exponential ε) | – | – | – |
| Random | – | – | – |
| Shortest path (BFS) | – | – | – |
-->

## Roadmap

- [x] Project skeleton
- [ ] Environment and unit tests
- [ ] Q-learning agent and epsilon schedules
- [ ] Baselines (random, BFS)
- [ ] Evaluation pipeline
- [ ] Plots and report

## Team Workflow

1. Never commit directly to `main`: create a branch (`feature/<short-description>`).
2. Keep functions typed and documented; add or update tests in `tests/`.
3. Make sure `python -m pytest` passes before opening a pull request.
4. At least one other team member reviews and merges the pull request.

## Team

| Name | Role | Contact |
|---|---|---|
| _Member 1_ | _e.g. Environment & tests_ | _@github-handle_ |
| _Member 2_ | _e.g. Q-learning & experiments_ | _@github-handle_ |
| _Member 3_ | _e.g. Baselines, evaluation & plots_ | _@github-handle_ |

_Course:_ Digital Automation Engineering — University of Modena and Reggio Emilia (UNIMORE), A.Y. 2026/2027

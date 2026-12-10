# Warehouse

Project for the Artificial Intelligence and Data Science course at UNIMORE (A.Y. 2026/2027).

We train a tabular Q-learning agent to move through a warehouse grid and reach a
delivery point. Moves are noisy: sometimes the agent "slips" and goes sideways
instead of where it wanted to go. We compare two ways of decaying epsilon during
training, and check the learned policies against a random policy and a plain
BFS shortest path.

<p align="center">
  <img src="assets/demo.gif" alt="Agent moving in the warehouse grid" width="520">
</p>

The GIF above is a mock-up of the default layout (blue = start, green = goal,
brown = shelves, red = hazards). The agent slips at step 5 and then finds a new
way to the goal. It was made with a throwaway script, not by our code; replace it
with a real run once the code works.

## Setup

You need Python 3.10 or newer.

```bash
git clone https://github.com/Yaselam97/Warehouse.git
cd Warehouse
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running it

Nothing runs yet: every function is a stub that raises `NotImplementedError`.
Once the code is written, this is the plan.

Train Q-learning for both epsilon schedules on every seed in the config:

```bash
python -m experiments.train --config configs/default.yaml
```

Evaluate all four methods on the same held-out seeds:

```bash
python -m experiments.run_eval --config configs/default.yaml
```

Run the tests:

```bash
python -m pytest
```

Run everything from the repo root, otherwise `import src` will fail.

Outputs go to `results/`, which is not tracked by git:

- `results/qtables/` – saved Q-tables (`.npy`)
- `results/logs/` – training logs, one file per run
- `results/eval/summary.csv` – evaluation numbers
- `results/figures/` – learning curves, bar charts, action maps

## Where things are

```text
configs/default.yaml     all parameters (grid, rewards, alpha, gamma, epsilon, seeds)
src/env.py               the grid world: reset, step, slip, render
src/qlearning.py         Q-learning agent and the two epsilon schedules
src/baselines.py         random policy and BFS shortest-path policy
src/evaluate.py          runs a frozen policy on fixed seeds and collects metrics
src/plots.py             learning curves, bar charts, action maps
experiments/train.py     training script
experiments/run_eval.py  evaluation script
tests/test_env.py        tests for the environment
assets/                  images for this README
report/                  the written report
```

## How the experiment works

**Environment.** The grid is `height x width`. Cells are numbered
`row * width + col`, so a state is just an integer and the Q-table is a 2D
array. There are four actions: up, right, down, left. With probability
`slip_prob` the move is replaced by one of the two sideways moves, chosen at
random. Walking into a shelf or off the edge leaves the agent where it is.
Each step costs `-1`, the goal gives `+10`, a hazard gives `-10`. These are
placeholder values; we still need to agree on them.

**Training.** Standard Q-learning:

```text
Q(s, a) += alpha * (r + gamma * max_a' Q(s', a') - Q(s, a))
```

When the episode ends at the goal, the target is just `r`. When it is cut off
by `max_steps`, we still bootstrap, because the agent didn't actually reach an
end state.

Epsilon goes down in one of two ways:

- linear: from `start` to `end` over `decay_episodes`, then stays at `end`
- exponential: `max(end, start * decay_rate ** episode)`

**Evaluation.** After training, the Q-table is frozen and the agent always picks
the best action, with no more exploration. Every method plays the same list
of seeds, so the slips are the same for everyone and the comparison is fair.
These seeds start at `seed_offset` and never overlap the training seeds.

For each method we record:

- how often it reaches the goal
- how many steps it takes
- how many hazard cells it steps on

## Results

Nothing yet.

| Method | Reaches goal | Steps | Hazard entries |
|---|---|---|---|
| Q-learning, linear epsilon | | | |
| Q-learning, exponential epsilon | | | |
| Random | | | |
| BFS shortest path | | | |

## To do

- [x] Project skeleton
- [ ] Environment + tests
- [ ] Q-learning and epsilon schedules
- [ ] Random and BFS baselines
- [ ] Evaluation
- [ ] Plots
- [ ] Report

## How we work

- Don't push to `main`. Make a branch (`feature/something`) and open a pull request.
- Someone else reviews it before it gets merged.
- Run `python -m pytest` before opening the PR.
- If you change a function signature, say so in the group chat, because the other two are probably using it.

## Team

| Name | Working on | GitHub |
|---|---|---|
| | Environment and tests | |
| | Q-learning and experiments | |
| | Baselines, evaluation and plots | |

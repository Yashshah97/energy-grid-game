# Energy Grid Educational Game

Immerse yourself in the world of energy management as you navigate the complex dynamics of power grids through this interactive terminal-based game. By mastering the art of load forecasting, you'll gain a deeper understanding of the intricate relationships between supply and demand. With its intuitive design and focus on core concepts, this educational tool is perfect for anyone looking to dive into the world of energy grid management.

## What makes it unique

Combines power load forecasting with a terminal puzzle game that teaches the domain's core concepts — a niche where few ready-made tools exist.

## Features

- **`energy_grid_game/grid_game.py`** — Main game logic
- **`energy_grid_game/models.py`** — Domain models and data structures
- **`energy_grid_game/forecasters.py`** — Load forecasting algorithms and strategies
- **`energy_grid_game/puzzles.py`** — Puzzle generation and management
- **`energy_grid_game/utils.py`** — Utility functions for game operations and testing
- **`energy_grid_game/tests.py`** — Unit tests and test fixtures

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/energy-grid-game.git
cd energy-grid-game

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
energy-grid-game/
├── energy_grid_game/
│   ├── grid_game.py
│   ├── models.py
│   ├── forecasters.py
│   ├── puzzles.py
│   ├── utils.py
│   ├── tests.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **energy-grid** · Archetype: **game** ·
Built autonomously by JARVIS on 2026-12-30. MIT licensed.

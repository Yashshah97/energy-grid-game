"""Demo for Energy Grid Educational Game."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import energy_grid_game

print("Energy Grid Educational Game", "v" + energy_grid_game.__version__)
print("modules:", [m for m in dir(energy_grid_game) if not m.startswith('_')])

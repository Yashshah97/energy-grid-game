'''Unit tests and test fixtures for energy grid game'''

import unittest
from io import StringIO
import sys

class Capturing(list):
    'Context manager to capture stdout'
    def __enter__(self):
        self.stdout = sys.stdout
        sys.stdout = self._stdout = StringIO()
        return self

    def __exit__(self, *args):
        sys.stdout = self.stdout
        self.extend(self._stdout.getvalue().splitlines())

class TestEnergyGridGame(unittest.TestCase):

    def test_game_init(self):
        'Test game initialization'
        from energy_grid_game import EnergyGridGame
        game = EnergyGridGame()
        self.assertEqual(game.grid_size, 10)
        self.assertEqual(game.load_forecast, [])

    @staticmethod
    def _run_game(commands):
        'Run the game with given commands and return output'
        from energy_grid_game import EnergyGridGame
        game = EnergyGridGame()
        for command in commands:
            game._parse_command(command)
        sys.stdout = StringIO()
        game._print_grid()
        return sys.stdout.getvalue().splitlines()

    def test_load_forecast(self):
        'Test load forecast calculation'
        commands = ['add_load 1 2', 'add_load 3 4']
        output = self._run_game(commands)
        self.assertEqual(len(output), 5)

if __name__ == '__main__':
    unittest.main()

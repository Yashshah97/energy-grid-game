"""Smoke tests for grid_game."""
import unittest

from energy_grid_game import grid_game


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(grid_game, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(grid_game) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()

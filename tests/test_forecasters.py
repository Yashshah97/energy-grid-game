"""Smoke tests for forecasters."""
import unittest

from energy_grid_game import forecasters


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(forecasters, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(forecasters) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()

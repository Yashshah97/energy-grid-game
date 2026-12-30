import unittest
from energy_grid_game import tests

class TestTests(unittest.TestCase):

    def test_test_game_init(self):
        'Test test_game_init function'
        self.assertEqual(tests.TestEnergyGridGame().grid_size, 10)

    def test_test_load_forecast(self):
        'Test test_load_forecast function'
        from io import StringIO
        with StringIO() as f:
            sys.stdout = f
            tests.TestEnergyGridGame()._run_game(['add_load 1 2', 'add_load 3 4'])
            self.assertEqual(len(f.getvalue().splitlines()), 5)

    def test_capture_stdout(self):
        'Test Capturing context manager'
        with tests.Capturing() as capture:
            print('Hello, world!')
        self.assertEqual(capture[-1], 'Hello, world!')

if __name__ == '__main__':
    unittest.main()

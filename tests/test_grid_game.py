import unittest
from energy_grid_game import grid_game

class TestGridGame(unittest.TestCase):

    def test_init(self):
        game = grid_game.GridGame()
        self.assertEqual(game.rows, 5)
        self.assertEqual(game.cols, 5)

    def test_display_grid(self):
        game = grid_game.GridGame()
        original_stdout = sys.stdout
        with io.StringIO() as fake_stdout:
            sys.stdout = fake_stdout
            game.display_grid()
            output = fake_stdout.getvalue().strip()
            sys.stdout = original_stdout
            self.assertIn("Current Grid:", output)

    def test_move_player(self):
        game = grid_game.GridGame()
        game.move_player("right")
        self.assertEqual(game.player_position, (1, 2))

    def test_check_win(self):
        game = grid_game.GridGame()
        game.grid[game.player_position[0]][game.player_position[1]] = [10]
        self.assertTrue(game.check_win())

if __name__ == "__main__":
    unittest.main()

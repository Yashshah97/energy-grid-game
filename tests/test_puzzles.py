import unittest
from energy_grid_game import puzzles

class TestPuzzles(unittest.TestCase):

    def test_create_puzzle(self):
        puzzle = puzzles.create_puzzle(10, 'simple')
        self.assertIsInstance(puzzle, puzzles.SimplePuzzle)
        self.assertEqual(puzzle.num_nodes, 10)

    def test_simple_puzzle_generate(self):
        puzzle = puzzles.create_puzzle(5, 'simple')
        state = puzzle.generate()
        self.assertEqual(len(state), 5)
        for node in state:
            self.assertIn('load', state[node])
            self.assertIn('rule', state[node])

    def test_complex_puzzle_generate(self):
        puzzle = puzzles.create_puzzle(3, 'complex')
        state = puzzle.generate()
        self.assertEqual(len(state), 3)
        for node in state:
            self.assertIn('load', state[node])
            self.assertIn('rule', state[node])

if __name__ == '__main__':
    unittest.main()

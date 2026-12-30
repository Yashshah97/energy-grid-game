"""
Module for puzzle generation and management.

Provides classes and functions to create puzzles with a mix of simple and complex rules.
"""

import random

class Puzzle:
    """Base class for all puzzles."""
    
    def __init__(self, num_nodes):
        """
        Initialize the puzzle with the number of nodes.

        :param num_nodes: Number of nodes in the grid
        """
        self.num_nodes = num_nodes

    def generate(self):
        """
        Generate a random puzzle.

        :return: A dictionary representing the puzzle's state
        """
        raise NotImplementedError


class SimplePuzzle(Puzzle):
    """A simple puzzle with basic rules."""

    def __init__(self, num_nodes):
        super().__init__(num_nodes)
        self.rules = ['simple_rule1', 'simple_rule2']

    def generate(self):
        # Generate a random state for the simple puzzle
        state = {
            node: {'load': random.randint(0, 100), 'rule': random.choice(self.rules)}
            for node in range(self.num_nodes)
        }
        return state


class ComplexPuzzle(Puzzle):
    """A complex puzzle with more rules."""

    def __init__(self, num_nodes):
        super().__init__(num_nodes)
        self.rules = ['complex_rule1', 'complex_rule2', 'complex_rule3']

    def generate(self):
        # Generate a random state for the complex puzzle
        state = {
            node: {'load': random.randint(0, 100), 'rule': random.choice(self.rules)}
            for node in range(self.num_nodes)
        }
        return state


def create_puzzle(num_nodes, puzzle_type='simple'):
    """
    Create a new puzzle instance.

    :param num_nodes: Number of nodes in the grid
    :param puzzle_type: Type of puzzle to create (simple or complex)
    :return: A Puzzle instance
    """
    if puzzle_type == 'simple':
        return SimplePuzzle(num_nodes)
    elif puzzle_type == 'complex':
        return ComplexPuzzle(num_nodes)
    else:
        raise ValueError("Invalid puzzle type")

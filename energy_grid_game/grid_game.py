"""
Energy Grid Game - Main Game Logic Module

This module contains the main game logic for the energy grid educational game.

Classes:
    GridGame: The main game class that manages the game state and flow.
"""

class GridGame:
    """
    The main game class that manages the game state and flow.

    Attributes:
        rows (int): The number of rows in the grid.
        cols (int): The number of columns in the grid.
        grid (list): A 2D list representing the grid, where each element is a load value.
        player_position (tuple): The current position of the player in the grid.
    """

    def __init__(self):
        self.rows = 5
        self.cols = 5
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.player_position = (1, 1)

    def display_grid(self):
        """
        Display the current state of the grid.
        """
        print("Current Grid:")
        for row in self.grid:
            print(" ".join(str(x) for x in row))

    def move_player(self, direction):
        """
        Move the player to a new position based on the given direction.

        Args:
            direction (str): The direction to move the player. Can be 'up', 'down', 'left', or 'right'.
        """
        if direction == "up" and self.player_position[0] > 0:
            self.player_position = (self.player_position[0] - 1, self.player_position[1])
        elif direction == "down" and self.player_position[0] < self.rows - 1:
            self.player_position = (self.player_position[0] + 1, self.player_position[1])
        elif direction == "left" and self.player_position[1] > 0:
            self.player_position = (self.player_position[0], self.player_position[1] - 1)
        elif direction == "right" and self.player_position[1] < self.cols - 1:
            self.player_position = (self.player_position[0], self.player_position[1] + 1)

    def check_win(self):
        """
        Check if the player has won the game.

        Returns:
            bool: True if the player has won, False otherwise.
        """
        return all(x == 10 for x in self.grid[self.player_position[0]][self.player_position[1]])


# Example usage
if __name__ == "__main__":
    game = GridGame()
    while True:
        game.display_grid()
        direction = input("Enter a direction (up, down, left, right): ")
        game.move_player(direction)
        if game.check_win():
            print("Congratulations, you won!")
            break

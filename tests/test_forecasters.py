import unittest
from energy_grid_game import forecasters

class TestForecasters(unittest.TestCase):

    def test_naive_forecaster(self):
        history = [1, 2, 3]
        forecaster = forecasters.NaiveForecaster(history)
        self.assertEqual(forecaster.predict(0), 1)

    def test_simple_moving_average_forecaster(self):
        history = [1, 2, 3, 4, 5]
        forecaster = forecasters.SimpleMovingAverageForecaster(history, window_size=3)
        self.assertAlmostEqual(forecaster.predict(0), (1 + 2 + 3) / 3)

    def test_exponential_smoothing_forecaster(self):
        history = [1, 2, 3]
        forecaster = forecasters.ExponentialSmoothingForecaster(history, alpha=0.5)
        self.assertAlmostEqual(forecaster.predict(0), (1 * 0.5 + 2 * 0.5))

    def test_get_forecaster(self):
        history = [1, 2, 3]
        forecaster = forecasters.get_forecaster('naive', history=history)
        self.assertIsInstance(forecaster, forecasters.NaiveForecaster)

if __name__ == '__main__':
    unittest.main()

"""
Module for load forecasting algorithms and strategies.

This module provides classes for different types of forecasters. Each forecaster has a specific strategy for predicting the future power load.
"""

class NaiveForecaster:
    """
    A naive forecaster that uses historical data to make predictions.

    This forecaster assumes that the power load will be the same as it was in the previous period.
    """

    def __init__(self, history):
        self.history = history

    def predict(self, current_period):
        return self.history[-1]


class SimpleMovingAverageForecaster:
    """
    A simple moving average forecaster.

    This forecaster calculates the average power load over a specified number of previous periods and uses it as the prediction.
    """

    def __init__(self, history, window_size):
        self.history = history
        self.window_size = window_size

    def predict(self, current_period):
        return sum(self.history[-self.window_size:]) / self.window_size


class ExponentialSmoothingForecaster:
    """
    An exponential smoothing forecaster.

    This forecaster uses a weighted average of the previous power load and the new power load to make predictions.
    """

    def __init__(self, history, alpha):
        self.history = history
        self.alpha = alpha

    def predict(self, current_period):
        if not self.history:
            return 0
        else:
            return (1 - self.alpha) * self.history[-1] + self.alpha * current_period


def get_forecaster(name, **kwargs):
    """
    Get a forecaster instance by name.

    Args:
        name (str): The type of forecaster to instantiate.
        **kwargs: Additional keyword arguments for the forecaster's constructor.

    Returns:
        Forecaster: An instance of the specified forecaster class.
    """

    forecasters = {
        'naive': NaiveForecaster,
        'simple_moving_average': SimpleMovingAverageForecaster,
        'exponential_smoothing': ExponentialSmoothingForecaster
    }

    return forecasters[name](**kwargs)

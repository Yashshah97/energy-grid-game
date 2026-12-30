"""
Utility functions for energy grid game operations and testing.

This module provides utility functions used by the game logic and tests. It is designed to be self-contained,
with no dependencies on other modules.
"""

def get_random_load():
    """
    Generate a random power load between 0 and 100 MW.

    Returns:
        float: Random power load in MW.
    """
    return round(random.uniform(0, 100), 2)

def get_random_demand():
    """
    Generate a random demand between 0 and 100 MWh.

    Returns:
        float: Random demand in MWh.
    """
    return round(random.uniform(0, 100), 2)

def calculate_generation(load, efficiency):
    """
    Calculate the required generation based on load and efficiency.

    Args:
        load (float): Power load in MW.
        efficiency (float): Generator efficiency as a decimal value between 0 and 1.

    Returns:
        float: Required generation in MW.
    """
    return round(load / efficiency, 2)

def calculate_revenue(generation, price):
    """
    Calculate revenue based on generated power and market price.

    Args:
        generation (float): Generated power in MW.
        price (float): Market price per MWh.

    Returns:
        float: Revenue in $/MWh.
    """
    return round(generation * price, 2)

def assert_close(a, b, delta=1e-6):
    """
    Assert two values are close to each other within a given tolerance.

    Args:
        a (float): First value.
        b (float): Second value.
        delta (float): Tolerance as a decimal value. Defaults to 1e-6.
    """
    assert abs(a - b) <= delta

"""
Domain models and data structures for Energy Grid Educational Game.

This module contains classes representing the game's domain objects,
such as Power Plants, Transmission Lines, and Weather Forecast.
"""

class PowerPlant:
    """Represents a power plant in the energy grid."""
    
    def __init__(self, name: str, capacity: int):
        """
        Initializes a PowerPlant instance.

        Args:
            name (str): Name of the power plant.
            capacity (int): Capacity of the power plant in MW.
        """
        self.name = name
        self.capacity = capacity

    def __repr__(self) -> str:
        return f"PowerPlant(name='{self.name}', capacity={self.capacity}MW)"


class TransmissionLine:
    """Represents a transmission line connecting two power plants."""
    
    def __init__(self, name: str, from_plant: PowerPlant, to_plant: PowerPlant):
        """
        Initializes a TransmissionLine instance.

        Args:
            name (str): Name of the transmission line.
            from_plant (PowerPlant): Power plant at the start of the line.
            to_plant (PowerPlant): Power plant at the end of the line.
        """
        self.name = name
        self.from_plant = from_plant
        self.to_plant = to_plant

    def __repr__(self) -> str:
        return f"TransmissionLine(name='{self.name}', from={self.from_plant}, to={self.to_plant})"


class WeatherForecast:
    """Represents a weather forecast for the energy grid."""
    
    def __init__(self, date: str, temperature: int):
        """
        Initializes a WeatherForecast instance.

        Args:
            date (str): Date of the weather forecast.
            temperature (int): Temperature in degrees Celsius.
        """
        self.date = date
        self.temperature = temperature

    def __repr__(self) -> str:
        return f"WeatherForecast(date='{self.date}', temperature={self.temperature}°C)"

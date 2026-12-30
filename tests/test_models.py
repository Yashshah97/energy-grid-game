import unittest
from energy_grid_game import models

class TestModels(unittest.TestCase):
    def test_power_plant_init(self):
        plant = models.PowerPlant("Test Plant", 100)
        self.assertEqual(plant.name, "Test Plant")
        self.assertEqual(plant.capacity, 100)

    def test_transmission_line_init(self):
        plant1 = models.PowerPlant("Plant 1", 50)
        plant2 = models.PowerPlant("Plant 2", 75)
        line = models.TransmissionLine("Test Line", plant1, plant2)
        self.assertEqual(line.name, "Test Line")
        self.assertEqual(line.from_plant, plant1)
        self.assertEqual(line.to_plant, plant2)

    def test_weather_forecast_init(self):
        forecast = models.WeatherForecast("2023-01-01", 20)
        self.assertEqual(forecast.date, "2023-01-01")
        self.assertEqual(forecast.temperature, 20)

if __name__ == "__main__":
    unittest.main()

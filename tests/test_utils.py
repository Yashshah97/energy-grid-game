import unittest
from energy_grid_game import utils

class TestUtils(unittest.TestCase):
    def test_get_random_load(self):
        load1 = utils.get_random_load()
        load2 = utils.get_random_load()
        self.assertGreaterEqual(load1, 0)
        self.assertLessEqual(load1, 100)
        self.assertNotEqual(load1, load2)

    def test_get_random_demand(self):
        demand1 = utils.get_random_demand()
        demand2 = utils.get_random_demand()
        self.assertGreaterEqual(demand1, 0)
        self.assertLessEqual(demand1, 100)
        self.assertNotEqual(demand1, demand2)

    def test_calculate_generation(self):
        load = 50
        efficiency = 0.8
        generation = utils.calculate_generation(load, efficiency)
        self.assertEqual(generation, round(62.5, 2))

    def test_calculate_revenue(self):
        generation = 100
        price = 20
        revenue = utils.calculate_revenue(generation, price)
        self.assertEqual(revenue, 2000)

    def test_assert_close(self):
        a = 1.000001
        b = 1.000002
        utils.assert_close(a, b)

if __name__ == '__main__':
    unittest.main()

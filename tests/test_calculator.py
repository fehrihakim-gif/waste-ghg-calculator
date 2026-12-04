import math
import unittest

from waste_ghg import landfill_emissions, open_burning_emissions, read_composition


class OpenBurningTests(unittest.TestCase):
    def test_one_tonne_of_plastic(self):
        r = open_burning_emissions(1.0, {"plastics": 1.0})
        # 1 t x dm 1.0 x CF 0.75 x FCF 1.0 x OF 0.58 x 44/12
        self.assertAlmostEqual(r["co2_fossil_t"], 0.75 * 0.58 * 44 / 12)
        self.assertAlmostEqual(r["ch4_t"], 0.0065)
        self.assertAlmostEqual(r["n2o_t"], 0.00015)

    def test_food_waste_has_no_fossil_co2(self):
        r = open_burning_emissions(100.0, {"food": 1.0})
        self.assertEqual(r["co2_fossil_t"], 0.0)


class CompositionTests(unittest.TestCase):
    def test_percentages_are_converted(self):
        c = read_composition({"food": "60", "plastics": "40"})
        self.assertAlmostEqual(c["food"], 0.6)
        self.assertAlmostEqual(sum(c.values()), 1.0)


class LandfillTests(unittest.TestCase):
    def test_single_deposit_decays_from_next_year(self):
        k = 0.17
        years = [
            {"year": 2020, "waste_t": 1000.0, "composition": {"food": 1.0},
             "mcf": 1.0, "oxidation": 0.0, "recovered_ch4_t": 0.0},
            {"year": 2021, "waste_t": 0.0, "composition": {"food": 1.0},
             "mcf": 1.0, "oxidation": 0.0, "recovered_ch4_t": 0.0},
        ]
        r = landfill_emissions(years, k)
        self.assertEqual(r[0]["ch4_generated_t"], 0.0)
        ddocm = 1000 * 0.15 * 0.5 * 1.0
        expected = ddocm * (1 - math.exp(-k)) * 0.5 * 16 / 12
        self.assertAlmostEqual(r[1]["ch4_generated_t"], expected)


if __name__ == "__main__":
    unittest.main()

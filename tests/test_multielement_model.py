
import unittest

from ree_hfse.partitioning.multielement_model import (
    multielement_rayleigh
)


class TestMultielementModel(unittest.TestCase):

    def setUp(self):
        self.initial = {
            "La": 50.0,
            "Yb": 10.0,
            "Zr": 100.0
        }

        self.modes = {
            "clinopyroxene": 0.5,
            "amphibole": 0.5
        }

        self.kd = {
            "La": {
                "clinopyroxene": 0.1,
                "amphibole": 0.2
            },
            "Yb": {
                "clinopyroxene": 0.5,
                "amphibole": 1.5
            },
            "Zr": {
                "clinopyroxene": 0.2,
                "amphibole": 0.4
            }
        }

    def test_bulk_partition_coefficients(self):
        result = multielement_rayleigh(
            self.initial, self.modes, self.kd, 0.5
        )

        self.assertAlmostEqual(result["La"]["D_bulk"], 0.15)
        self.assertAlmostEqual(result["Yb"]["D_bulk"], 1.0)

    def test_mass_balance(self):
        result = multielement_rayleigh(
            self.initial, self.modes, self.kd, 0.4
        )

        for element in self.initial:
            self.assertAlmostEqual(
                result[element]["mass_balance_error"],
                0.0,
                places=9
            )

    def test_incompatible_element_enrichment(self):
        result = multielement_rayleigh(
            self.initial, self.modes, self.kd, 0.5
        )

        self.assertGreater(
            result["La"]["residual_melt"],
            self.initial["La"]
        )

    def test_invalid_melt_fraction(self):
        with self.assertRaises(ValueError):
            multielement_rayleigh(
                self.initial, self.modes, self.kd, 1.5
            )


if __name__ == "__main__":
    unittest.main()

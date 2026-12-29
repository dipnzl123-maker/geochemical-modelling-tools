
import unittest

from ree_hfse.partitioning.rayleigh_trace_elements import (
    calculate_bulk_partition_coefficient,
    rayleigh_residual_melt
)


class TestRayleighModel(unittest.TestCase):

    def test_bulk_partition_coefficient(self):
        modes = {"clinopyroxene": 0.5, "feldspar": 0.5}
        kd = {"clinopyroxene": 2.0, "feldspar": 0.2}

        result = calculate_bulk_partition_coefficient(modes, kd)

        self.assertAlmostEqual(result, 1.1)

    def test_initial_melt_fraction(self):
        result = rayleigh_residual_melt(100, 1.0, 0.5)
        self.assertAlmostEqual(result, 100)

    def test_compatible_element(self):
        result = rayleigh_residual_melt(100, 0.5, 2.0)
        self.assertAlmostEqual(result, 50)

    def test_incompatible_element(self):
        result = rayleigh_residual_melt(100, 0.5, 0.0)
        self.assertAlmostEqual(result, 200)

    def test_elemental_mass_balance(self):
        C0 = 100.0
        F = 0.5
        D = 0.5

        residual_melt = rayleigh_residual_melt(C0, F, D)

        accumulated_solid = C0 * (1 - F**D) / (1 - F)

        reconstructed = (
            F * residual_melt
            + (1 - F) * accumulated_solid
        )

        self.assertAlmostEqual(reconstructed, C0)


if __name__ == "__main__":
    unittest.main()

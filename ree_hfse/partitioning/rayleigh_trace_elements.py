
"""
REE-HFSE fractional crystallization model.

Calculates residual melt concentrations using the
Rayleigh fractional crystallization equation.

C_liquid = C0 * F^(D_bulk - 1)

D_bulk = sum(X_i * Kd_i)

X_i = mass fraction of each crystallizing mineral
Kd_i = mineral-melt partition coefficient

This initial implementation assumes constant D_bulk.
"""

def calculate_bulk_partition_coefficient(mineral_modes, partition_coefficients):
    """
    Calculate bulk partition coefficient.

    mineral_modes: dictionary of mineral mass fractions
    partition_coefficients: dictionary of mineral Kd values
    """

    if not mineral_modes:
        raise ValueError("Mineral modes cannot be empty.")

    if abs(sum(mineral_modes.values()) - 1.0) > 1e-6:
        raise ValueError("Mineral modes must sum to 1.")

    if set(mineral_modes) != set(partition_coefficients):
        raise ValueError("Mineral names must match in both dictionaries.")

    if any(mode < 0 for mode in mineral_modes.values()):
        raise ValueError("Mineral modes cannot be negative.")

    if any(kd < 0 for kd in partition_coefficients.values()):
        raise ValueError("Partition coefficients cannot be negative.")

    return sum(
        mineral_modes[mineral] * partition_coefficients[mineral]
        for mineral in mineral_modes
    )


def rayleigh_residual_melt(C0, F, D_bulk):
    """
    Calculate residual melt concentration.

    C0: initial concentration
    F: remaining melt fraction
    D_bulk: bulk partition coefficient
    """

    if C0 < 0:
        raise ValueError("Initial concentration cannot be negative.")

    if not 0 < F <= 1:
        raise ValueError("F must be greater than 0 and at most 1.")

    if D_bulk < 0:
        raise ValueError("D_bulk cannot be negative.")

    return C0 * F ** (D_bulk - 1)


if __name__ == "__main__":

    # Illustrative example only; not Siwana fitted parameters.

    mineral_modes = {
        "clinopyroxene": 0.35,
        "amphibole": 0.30,
        "feldspar": 0.30,
        "accessory": 0.05
    }

    kd_values = {
        "clinopyroxene": 0.5,
        "amphibole": 0.8,
        "feldspar": 0.1,
        "accessory": 5.0
    }

    initial_concentration = 100.0
    remaining_melt_fraction = 0.5

    D_bulk = calculate_bulk_partition_coefficient(
        mineral_modes, kd_values
    )

    final_concentration = rayleigh_residual_melt(
        initial_concentration,
        remaining_melt_fraction,
        D_bulk
    )

    print("Bulk partition coefficient:", D_bulk)
    print("Residual melt concentration:", final_concentration)

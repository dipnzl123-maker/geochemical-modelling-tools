
"""
Multielement Rayleigh fractional crystallization model.

Calculates independent residual melt concentrations for
REE and HFSE using element-specific bulk partition coefficients.

C_liquid = C0 * F^(D_bulk - 1)

D_bulk(element) = sum(X_mineral * Kd_mineral,element)

The average composition of the accumulated removed solid
is calculated by elemental mass balance.

Assumptions:
- Constant bulk mineral proportions.
- Constant mineral-melt Kd values.
- Perfect fractional removal of solids.
- No fluid exsolution or accessory-mineral saturation feedback.
"""

def multielement_rayleigh(
    initial_concentrations,
    mineral_modes,
    partition_coefficients,
    F
):
    if not 0 < F <= 1:
        raise ValueError("F must be greater than 0 and at most 1.")

    if abs(sum(mineral_modes.values()) - 1.0) > 1e-6:
        raise ValueError("Mineral modes must sum to 1.")

    if any(x < 0 for x in mineral_modes.values()):
        raise ValueError("Mineral modes cannot be negative.")

    results = {}

    for element, C0 in initial_concentrations.items():

        if C0 < 0:
            raise ValueError("Concentrations cannot be negative.")

        if element not in partition_coefficients:
            raise ValueError(f"Missing Kd data for {element}")

        element_kd = partition_coefficients[element]

        if set(element_kd) != set(mineral_modes):
            raise ValueError(
                f"Mineral Kd data incomplete for {element}"
            )

        if any(kd < 0 for kd in element_kd.values()):
            raise ValueError("Kd values cannot be negative.")

        D_bulk = sum(
            mineral_modes[mineral] * element_kd[mineral]
            for mineral in mineral_modes
        )

        C_liquid = C0 * F ** (D_bulk - 1)

        if F < 1:
            C_solid_average = (
                C0 - F * C_liquid
            ) / (1 - F)
        else:
            C_solid_average = None

        reconstructed = (
            F * C_liquid
            + (1 - F) * C_solid_average
            if F < 1 else C0
        )

        results[element] = {
            "D_bulk": D_bulk,
            "residual_melt": C_liquid,
            "average_removed_solid": C_solid_average,
            "mass_balance_error": reconstructed - C0
        }

    return results


if __name__ == "__main__":

    # Synthetic demonstration only.
    # Replace with experimentally constrained Kd values.

    initial = {
        "La": 50.0,
        "Ce": 100.0,
        "Nd": 40.0,
        "Yb": 5.0,
        "Zr": 300.0,
        "Nb": 50.0
    }

    modes = {
        "clinopyroxene": 0.40,
        "amphibole": 0.30,
        "feldspar": 0.30
    }

    kd = {
        "La": {
            "clinopyroxene": 0.10,
            "amphibole": 0.20,
            "feldspar": 0.05
        },
        "Ce": {
            "clinopyroxene": 0.15,
            "amphibole": 0.25,
            "feldspar": 0.05
        },
        "Nd": {
            "clinopyroxene": 0.30,
            "amphibole": 0.50,
            "feldspar": 0.05
        },
        "Yb": {
            "clinopyroxene": 0.60,
            "amphibole": 1.50,
            "feldspar": 0.05
        },
        "Zr": {
            "clinopyroxene": 0.20,
            "amphibole": 0.30,
            "feldspar": 0.05
        },
        "Nb": {
            "clinopyroxene": 0.10,
            "amphibole": 0.20,
            "feldspar": 0.05
        }
    }

    results = multielement_rayleigh(
        initial, modes, kd, F=0.5
    )

    for element, values in results.items():
        print(
            element,
            "D_bulk =", round(values["D_bulk"], 4),
            "Residual melt =", round(values["residual_melt"], 3),
            "Mass balance error =",
            values["mass_balance_error"]
        )

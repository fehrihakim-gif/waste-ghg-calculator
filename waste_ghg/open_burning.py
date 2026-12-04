"""Emissions from open burning of waste (IPCC 2006 Vol 5, Chapter 5).

Covers waste burned in the open by households and waste burned at dumpsites.
Only fossil CO2 is counted. CO2 from biogenic carbon (food, paper, wood and
so on) is excluded, following IPCC practice.
"""

from . import factors as f


def open_burning_emissions(waste_burned_t, composition, gwp="AR5"):
    """Calculate emissions from burning `waste_burned_t` tonnes (wet weight).

    `composition` is a dict of waste fractions that sum to 1.
    Returns tonnes of CO2 (fossil), CH4, N2O and CO2-equivalent.
    """
    if waste_burned_t < 0:
        raise ValueError("waste burned cannot be negative")

    fossil_carbon_fraction = 0.0  # tonnes of fossil C oxidised per tonne wet waste
    dry_fraction = 0.0            # tonnes of dry matter per tonne wet waste
    for waste_type, share in composition.items():
        p = f.WASTE_PROPERTIES[waste_type]
        fossil_carbon_fraction += share * p["dm"] * p["cf"] * p["fcf"]
        dry_fraction += share * p["dm"]

    co2 = (waste_burned_t * fossil_carbon_fraction
           * f.OPEN_BURNING_OXIDATION_FACTOR * f.C_TO_CO2)
    ch4 = waste_burned_t * f.OPEN_BURNING_CH4_EF_G_PER_T_WET / 1e6
    n2o = waste_burned_t * dry_fraction * f.OPEN_BURNING_N2O_EF_G_PER_T_DRY / 1e6

    g = f.GWP[gwp]
    co2e = co2 + ch4 * g["ch4"] + n2o * g["n2o"]
    return {
        "co2_fossil_t": co2,
        "ch4_t": ch4,
        "n2o_t": n2o,
        "co2e_t": co2e,
    }

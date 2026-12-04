"""Methane from landfills and dumpsites with the IPCC first order decay (FOD)
method (IPCC 2006 Vol 5, Chapter 3).

Waste deposited in year T starts to decay in year T+1.
"""

import math

from . import factors as f


def weighted_doc(composition):
    """Degradable organic carbon of the mixed waste (fraction of wet weight)."""
    return sum(share * f.WASTE_PROPERTIES[t]["doc"]
               for t, share in composition.items())


def landfill_emissions(years, k, gwp="AR5"):
    """Run the FOD model for one site.

    `years` is a list of dicts sorted by year, each with:
        year, waste_t, composition, mcf, oxidation, recovered_ch4_t
    `k` is the decay rate per year.

    Returns one result dict per year.
    """
    decay = math.exp(-k)
    accumulated = 0.0  # DDOCm accumulated at the end of the previous year
    results = []

    for y in years:
        deposited = (y["waste_t"] * weighted_doc(y["composition"])
                     * f.DOCF * y["mcf"])
        decomposed = accumulated * (1 - decay)
        accumulated = deposited + accumulated * decay

        generated = decomposed * f.CH4_FRACTION * f.C_TO_CH4
        recovered = min(y["recovered_ch4_t"], generated)
        emitted = (generated - recovered) * (1 - y["oxidation"])

        results.append({
            "year": y["year"],
            "waste_t": y["waste_t"],
            "ch4_generated_t": generated,
            "ch4_recovered_t": recovered,
            "ch4_emitted_t": emitted,
            "co2e_t": emitted * f.GWP[gwp]["ch4"],
        })
    return results

"""Default factors from the 2006 IPCC Guidelines for National Greenhouse Gas
Inventories, Volume 5 (Waste).

Every value here is a default. Replace it with national or city data when you
have better information.
"""

# Waste categories used in the input files (column names).
WASTE_TYPES = [
    "food",
    "garden",
    "paper",
    "wood",
    "textiles",
    "nappies",
    "rubber_leather",
    "plastics",
    "metal",
    "glass",
    "other",
]

# Per waste type (IPCC 2006 Vol 5, Ch 2, Table 2.4):
#   dm  = dry matter content (fraction of wet weight)
#   cf  = total carbon content (fraction of dry weight)
#   fcf = fossil carbon fraction (fraction of total carbon)
#   doc = degradable organic carbon (fraction of wet weight)
WASTE_PROPERTIES = {
    "food":           {"dm": 0.40, "cf": 0.38, "fcf": 0.00, "doc": 0.15},
    "garden":         {"dm": 0.40, "cf": 0.49, "fcf": 0.00, "doc": 0.20},
    "paper":          {"dm": 0.90, "cf": 0.46, "fcf": 0.01, "doc": 0.40},
    "wood":           {"dm": 0.85, "cf": 0.50, "fcf": 0.00, "doc": 0.43},
    "textiles":       {"dm": 0.80, "cf": 0.50, "fcf": 0.20, "doc": 0.24},
    "nappies":        {"dm": 0.40, "cf": 0.70, "fcf": 0.10, "doc": 0.24},
    "rubber_leather": {"dm": 0.84, "cf": 0.67, "fcf": 0.20, "doc": 0.39},
    "plastics":       {"dm": 1.00, "cf": 0.75, "fcf": 1.00, "doc": 0.00},
    "metal":          {"dm": 1.00, "cf": 0.00, "fcf": 0.00, "doc": 0.00},
    "glass":          {"dm": 1.00, "cf": 0.00, "fcf": 0.00, "doc": 0.00},
    "other":          {"dm": 0.90, "cf": 0.03, "fcf": 1.00, "doc": 0.00},
}

# --- Open burning (IPCC 2006 Vol 5, Ch 5) ---------------------------------
OPEN_BURNING_OXIDATION_FACTOR = 0.58    # OF, Table 5.2
OPEN_BURNING_CH4_EF_G_PER_T_WET = 6500  # g CH4 per tonne of wet waste burned
OPEN_BURNING_N2O_EF_G_PER_T_DRY = 150   # g N2O per tonne of dry waste burned

# --- Landfills and dumpsites, first order decay (IPCC 2006 Vol 5, Ch 3) ----
DOCF = 0.5             # fraction of DOC that decomposes
CH4_FRACTION = 0.5     # F, fraction of CH4 in landfill gas

# Methane correction factor by site type (Table 3.1)
MCF = {
    "managed_anaerobic": 1.0,
    "managed_semi_aerobic": 0.5,
    "unmanaged_deep": 0.8,       # waste depth of 5 m or more
    "unmanaged_shallow": 0.4,    # waste depth under 5 m
    "uncategorised": 0.6,
}

# Default oxidation factor by site type (Table 3.2): 0.1 for managed sites
# covered with oxidising material, 0 otherwise.
OXIDATION = {
    "managed_anaerobic": 0.1,
    "managed_semi_aerobic": 0.1,
    "unmanaged_deep": 0.0,
    "unmanaged_shallow": 0.0,
    "uncategorised": 0.0,
}

# Decay rate k for bulk waste by climate zone (Table 3.3, per year)
DECAY_RATE_K = {
    "boreal_temperate_dry": 0.05,
    "boreal_temperate_wet": 0.09,
    "tropical_dry": 0.065,
    "tropical_wet": 0.17,
}

# --- Global warming potentials (100-year) ---------------------------------
GWP = {
    "AR4": {"ch4": 25.0, "n2o": 298.0},
    "AR5": {"ch4": 28.0, "n2o": 265.0},
    "AR6": {"ch4": 27.9, "n2o": 273.0},
}

C_TO_CO2 = 44.0 / 12.0
C_TO_CH4 = 16.0 / 12.0

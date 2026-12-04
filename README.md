# Waste-sector GHG calculator

A small Python tool that estimates greenhouse gas emissions from two parts of municipal solid waste management:

1. Open burning of waste, by households or at dumpsites (CO2, CH4 and N2O)
2. Methane from landfills and dumpsites, using the first order decay (FOD) method

Both follow the 2006 IPCC Guidelines for National Greenhouse Gas Inventories, Volume 5 (Waste), with IPCC default factors. You can replace any default with local data.

It runs on plain Python with no extra packages, and reads and writes CSV files, so you can prepare inputs and open results in Excel.

## Quick start

You need Python 3.9 or later.

```bash
git clone https://github.com/fehrihakim-gif/waste-ghg-calculator.git
cd waste-ghg-calculator
python calculate.py
```

This runs the sample data in `data/` and writes two files to `results/`:

- `open_burning_results.csv`
- `landfill_results.csv`

Other options:

```bash
python calculate.py --gwp AR6                  # use AR6 global warming potentials (AR4, AR5, AR6)
python calculate.py --end-year 2035            # keep counting landfill methane after the last deposit
python calculate.py --burning data/my_city.csv --landfill data/my_sites.csv
```

## Input files

Waste composition goes in the columns `food, garden, paper, wood, textiles, nappies, rubber_leather, plastics, metal, glass, other`. Enter fractions (0.48) or percentages (48). Blank cells count as zero. If a row does not add up to 100%, the tool rescales it and prints a warning.

### Open burning (`data/sample_open_burning.csv`)

| Column | Meaning |
|---|---|
| `name` | City or country |
| `source` | Free label, for example `household` or `dumpsite` |
| `year` | Year of the estimate |
| `waste_burned_t` | Tonnes of waste burned per year (wet weight) |
| composition columns | Share of each waste type |

### Landfills and dumpsites (`data/sample_landfill.csv`)

One row per site per year. Start from the first year of disposal, because methane from old waste keeps coming for decades.

| Column | Meaning |
|---|---|
| `site` | Site name |
| `year` | Year of disposal |
| `waste_t` | Tonnes of waste disposed that year (wet weight) |
| `site_type` | `managed_anaerobic`, `managed_semi_aerobic`, `unmanaged_deep`, `unmanaged_shallow` or `uncategorised` |
| `climate_zone` | `tropical_wet`, `tropical_dry`, `boreal_temperate_wet` or `boreal_temperate_dry` |
| `recovered_ch4_t` | Optional. Tonnes of CH4 captured and flared or used |
| `mcf`, `oxidation`, `k` | Optional. Your own values in place of the defaults |
| composition columns | Share of each waste type |

## Method

### Open burning (IPCC 2006, Vol 5, Ch 5)

- Fossil CO2 = waste burned × Σ (share × dry matter × carbon content × fossil carbon fraction) × oxidation factor (0.58) × 44/12
- CH4 = waste burned × 6,500 g per tonne (wet weight)
- N2O = dry waste burned × 150 g per tonne (dry weight)

CO2 from biogenic carbon (food, paper, wood, garden waste) is left out, as IPCC guidance requires.

### Landfills and dumpsites (IPCC 2006, Vol 5, Ch 3)

- Decomposable carbon deposited = waste × DOC × DOCf (0.5) × MCF
- Each year a share of the stock decays: stock × (1 − e^−k). Waste deposited in a year starts to decay the following year.
- CH4 generated = carbon decomposed × 0.5 × 16/12
- CH4 emitted = (CH4 generated − CH4 recovered) × (1 − oxidation)

### Default factors

| Waste type | Dry matter | Carbon (% of dry) | Fossil carbon (% of C) | DOC (% of wet) |
|---|---|---|---|---|
| Food | 40% | 38% | 0% | 15% |
| Garden | 40% | 49% | 0% | 20% |
| Paper and cardboard | 90% | 46% | 1% | 40% |
| Wood | 85% | 50% | 0% | 43% |
| Textiles | 80% | 50% | 20% | 24% |
| Nappies | 40% | 70% | 10% | 24% |
| Rubber and leather | 84% | 67% | 20% | 39% |
| Plastics | 100% | 75% | 100% | 0% |
| Metal, glass | 100% | 0% | 0% | 0% |
| Other inert | 90% | 3% | 100% | 0% |

| Site type | MCF | Default oxidation |
|---|---|---|
| Managed anaerobic | 1.0 | 0.1 |
| Managed semi-aerobic | 0.5 | 0.1 |
| Unmanaged, 5 m deep or more | 0.8 | 0 |
| Unmanaged, under 5 m deep | 0.4 | 0 |
| Uncategorised | 0.6 | 0 |

| Climate zone | Decay rate k (bulk waste) |
|---|---|
| Boreal and temperate, dry | 0.05 |
| Boreal and temperate, wet | 0.09 |
| Tropical, dry | 0.065 |
| Tropical, wet | 0.17 |

All factors are in `waste_ghg/factors.py`.

## Limitations

- The landfill model uses one decay rate for mixed waste. IPCC also allows a separate rate for each waste type, which this version does not do.
- It covers open burning and disposal sites only. Composting, incineration and wastewater are not included.
- Results are only as good as the waste quantities and composition you enter. For most cities the amount of waste burned is the biggest uncertainty.
- The sample data is invented for demonstration. It does not describe any real city or site.

## Tests

```bash
python -m unittest discover -s tests -t .
```

## Reference

IPCC (2006). 2006 IPCC Guidelines for National Greenhouse Gas Inventories, Volume 5: Waste. Chapters 2, 3 and 5. https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol5.html

## Author

Hakim Fehri, urban waste and environment management specialist. This is a personal project and not an official UN-Habitat tool.

## License

MIT. See `LICENSE`.

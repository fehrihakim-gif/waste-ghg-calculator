"""Run the calculator on CSV input files and write the results.

Usage:
    python calculate.py
    python calculate.py --gwp AR6
    python calculate.py --burning data/my_burning.csv --landfill data/my_sites.csv
"""

import argparse
import csv
from collections import defaultdict
from pathlib import Path

from waste_ghg import factors as f
from waste_ghg import landfill_emissions, open_burning_emissions, read_composition


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(v, 3) if isinstance(v, float) else v
                             for k, v in row.items()})


def optional_float(row, key, default):
    value = str(row.get(key, "") or "").strip()
    return float(value) if value else default


def run_open_burning(path, gwp):
    results = []
    for row in read_csv(path):
        label = f"{row['name']} ({row.get('source', '')})"
        composition = read_composition(row, label)
        r = open_burning_emissions(float(row["waste_burned_t"]), composition, gwp)
        results.append({
            "name": row["name"],
            "source": row.get("source", ""),
            "year": row.get("year", ""),
            "waste_burned_t": float(row["waste_burned_t"]),
            **r,
        })
    return results


def run_landfill(path, gwp, end_year=None):
    sites = defaultdict(list)
    for row in read_csv(path):
        sites[row["site"]].append(row)

    results = []
    for site, rows in sites.items():
        rows.sort(key=lambda r: int(r["year"]))
        first = rows[0]
        k = optional_float(first, "k", None)
        if k is None:
            k = f.DECAY_RATE_K[first["climate_zone"].strip()]

        years = []
        for row in rows:
            site_type = row["site_type"].strip()
            years.append({
                "year": int(row["year"]),
                "waste_t": float(row["waste_t"]),
                "composition": read_composition(row, f"{site} {row['year']}"),
                "mcf": optional_float(row, "mcf", f.MCF[site_type]),
                "oxidation": optional_float(row, "oxidation", f.OXIDATION[site_type]),
                "recovered_ch4_t": optional_float(row, "recovered_ch4_t", 0.0),
            })

        # Keep counting emissions after the last deposit, if asked
        last = years[-1]
        for year in range(last["year"] + 1, (end_year or last["year"]) + 1):
            years.append({**last, "year": year, "waste_t": 0.0,
                          "recovered_ch4_t": 0.0})

        for r in landfill_emissions(years, k, gwp):
            results.append({"site": site, **r})
    return results


def main():
    parser = argparse.ArgumentParser(description="Waste-sector GHG calculator")
    parser.add_argument("--burning", default="data/sample_open_burning.csv")
    parser.add_argument("--landfill", default="data/sample_landfill.csv")
    parser.add_argument("--gwp", default="AR5", choices=sorted(f.GWP))
    parser.add_argument("--end-year", type=int,
                        help="last year for landfill results (default: last year in the data)")
    parser.add_argument("--out", default="results")
    args = parser.parse_args()
    out = Path(args.out)

    if args.burning:
        burning = run_open_burning(args.burning, args.gwp)
        write_csv(out / "open_burning_results.csv", burning)
        total = sum(r["co2e_t"] for r in burning)
        print(f"Open burning: {len(burning)} rows, {total:,.0f} t CO2e ({args.gwp})")

    if args.landfill:
        landfill = run_landfill(args.landfill, args.gwp, args.end_year)
        write_csv(out / "landfill_results.csv", landfill)
        last_year = max(r["year"] for r in landfill)
        total = sum(r["co2e_t"] for r in landfill if r["year"] == last_year)
        print(f"Landfills: {last_year} emissions {total:,.0f} t CO2e ({args.gwp})")

    print(f"Results written to {out}/")


if __name__ == "__main__":
    main()

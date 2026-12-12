"""Build processed tables from the hand-transcribed source CSVs in data/raw/.

Every raw row carries its source, URL, source date and retrieval date. This script
only joins and derives; it never adds numbers of its own.

Usage: python src/build_dataset.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"

FOCUS = ["Egypt", "Kenya", "Nigeria", "South Africa", "Uganda", "Zimbabwe"]


def load(name):
    return pd.read_csv(RAW / name)


def ib_by_country():
    ib = load("ib_world_schools_by_country.csv")
    ib = ib.sort_values("ib_world_schools", ascending=False).reset_index(drop=True)
    total = ib["ib_world_schools"].sum()
    ib["share_of_africa_ib_schools_pct"] = (100 * ib["ib_world_schools"] / total).round(1)
    ib["rank"] = ib["ib_world_schools"].rank(ascending=False, method="min").astype(int)
    ib["region"] = ib["iso2"].map(REGION)
    cols = ["rank", "country", "iso2", "region", "ib_world_schools", "share_of_africa_ib_schools_pct",
            "pyp_schools", "myp_schools", "dp_schools", "cp_schools", "first_ib_teaching_year",
            "data_quality", "source", "source_url", "retrieved_utc", "notes"]
    return ib[cols]


REGION = {
    "DZ": "North", "EG": "North", "LY": "North", "MA": "North", "SD": "North", "TN": "North",
    "BJ": "West", "BF": "West", "CI": "West", "GH": "West", "LR": "West", "ML": "West", "NE": "West",
    "NG": "West", "SN": "West", "SL": "West", "TG": "West",
    "CM": "Central", "CG": "Central", "CD": "Central", "GA": "Central",
    "BI": "East", "ER": "East", "ET": "East", "KE": "East", "MG": "East", "MU": "East", "RW": "East",
    "SO": "East", "TZ": "East", "UG": "East",
    "AO": "Southern", "BW": "Southern", "SZ": "Southern", "LS": "Southern", "MW": "Southern",
    "MZ": "Southern", "NA": "Southern", "ZA": "Southern", "ZM": "Southern", "ZW": "Southern",
}


def ib_by_region(ib):
    g = ib.groupby("region").agg(countries=("country", "count"), ib_world_schools=("ib_world_schools", "sum"),
                                 dp_schools=("dp_schools", "sum")).reset_index()
    g["share_pct"] = (100 * g["ib_world_schools"] / g["ib_world_schools"].sum()).round(1)
    return g.sort_values("ib_world_schools", ascending=False)


def penetration(ib):
    doris = load("international_school_directory_doris.csv").set_index("country")
    nat = load("national_school_counts.csv").set_index("country")
    cam = load("cambridge_country_figures.csv")
    cam = cam[cam["metric"].str.startswith("schools")].sort_values("reference_year").groupby("country").last()
    ibi = ib.set_index("country")

    rows = []
    for c in FOCUS:
        r = {"country": c, "ib_schools_official": ibi.at[c, "ib_world_schools"],
             "ib_dp_schools_official": ibi.at[c, "dp_schools"]}
        for col, src in [("ib_schools_directory", "ib_curriculum"), ("british_schools_directory", "british_curriculum"),
                         ("cambridge_igcse_schools_directory", "cambridge_igcse"),
                         ("cambridge_a_level_schools_directory", "cambridge_a_level"),
                         ("intl_schools_listed_directory", "schools_listed")]:
            r[col] = doris.at[c, src] if c in doris.index else pd.NA
        if c in cam.index:
            r["cambridge_schools_best_public_figure"] = cam.at[c, "value"]
            r["cambridge_figure_year"] = cam.at[c, "reference_year"]
            r["cambridge_figure_source"] = cam.at[c, "source"]
        for col in ["reference_year", "all_schools", "secondary_schools"]:
            r[f"national_{col}"] = nat.at[c, col] if c in nat.index else pd.NA
        rows.append(r)
    p = pd.DataFrame(rows)

    def per_k(num, den):
        n, d = pd.to_numeric(num, errors="coerce"), pd.to_numeric(den, errors="coerce")
        return (1000 * n / d).round(2)

    p["ib_per_1000_all_schools"] = per_k(p["ib_schools_official"], p["national_all_schools"])
    p["ib_per_1000_secondary_schools"] = per_k(p["ib_dp_schools_official"], p["national_secondary_schools"])
    # Cambridge: low = directory IGCSE count (international schools only, 2026);
    # high = the larger of that and the best public Cambridge-sourced school count (older, all schools).
    cam_dir = pd.to_numeric(p["cambridge_igcse_schools_directory"], errors="coerce")
    cam_off = pd.to_numeric(p.get("cambridge_schools_best_public_figure"), errors="coerce")
    p["cambridge_schools_low"] = cam_dir.fillna(cam_off)
    p["cambridge_schools_high"] = pd.concat([cam_dir, cam_off], axis=1).max(axis=1)
    ib_n = pd.to_numeric(p["ib_schools_official"])
    for k in ["low", "high"]:
        p[f"cambridge_per_1000_secondary_{k}"] = per_k(p[f"cambridge_schools_{k}"], p["national_secondary_schools"])
        p[f"cambridge_to_ib_ratio_{k}"] = (p[f"cambridge_schools_{k}"] / ib_n).round(1)
    intl = pd.to_numeric(p["ib_dp_schools_official"]) + p["cambridge_schools_high"].fillna(0)
    p["national_curriculum_share_of_secondary_pct_lower_bound"] = (
        100 * (1 - intl / pd.to_numeric(p["national_secondary_schools"], errors="coerce"))).round(2)
    return p


def overview_vs_pages(ib):
    ov = load("ib_africa_overview_page.csv")
    ov = ov[ov["country"] != "Africa (total)"][["country", "ib_world_schools_stated"]]
    m = ov.merge(ib[["country", "ib_world_schools"]], on="country")
    m = m.rename(columns={"ib_world_schools_stated": "overview_page_jul2026",
                          "ib_world_schools": "country_page_dec2026"})
    m["difference"] = m["country_page_dec2026"] - m["overview_page_jul2026"]
    return m


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ib = ib_by_country()
    ib.to_csv(OUT / "africa_ib_schools_by_country.csv", index=False)
    ib_by_region(ib).to_csv(OUT / "africa_ib_schools_by_region.csv", index=False)
    penetration(ib).to_csv(OUT / "ib_vs_cambridge_vs_national_focus_countries.csv", index=False)
    overview_vs_pages(ib).to_csv(OUT / "ib_overview_vs_country_pages.csv", index=False)
    print(f"IB World Schools in Africa: {ib['ib_world_schools'].sum()} across {len(ib)} countries")
    print(f"Wrote {len(list(OUT.glob('*.csv')))} tables to {OUT}")


if __name__ == "__main__":
    main()

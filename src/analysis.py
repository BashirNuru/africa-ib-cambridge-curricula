"""Charts and summary tables for the IB vs Cambridge Africa project.

Run src/build_dataset.py first. Usage: python src/analysis.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
FIG = ROOT / "reports" / "figures"
TAB = ROOT / "reports" / "tables"

# Validated categorical palette (fixed order): IB, Cambridge IGCSE, Cambridge A Level, extra
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
SOURCE_NOTE = "Source: {}. Compiled {}."

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK2, "xtick.color": INK2,
    "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titleweight": "bold", "axes.titlesize": 12, "axes.titlelocation": "left",
    "figure.dpi": 110, "savefig.dpi": 160, "savefig.bbox": "tight",
})


def note(fig, text):
    fig.text(0.01, -0.02, text, fontsize=8, color=INK2, ha="left", va="top", wrap=True)


def ib_by_country(ib):
    d = ib.sort_values("ib_world_schools")
    fig, ax = plt.subplots(figsize=(8, 10))
    colors = [BLUE if q == "official" else "#84b9f3" for q in d["data_quality"]]
    ax.barh(d["country"], d["ib_world_schools"], color=colors, height=0.7)
    for y, v in enumerate(d["ib_world_schools"]):
        ax.text(v + 0.5, y, str(v), va="center", fontsize=8, color=INK)
    ax.set_title(f"IB World Schools by African country ({ib['ib_world_schools'].sum()} schools, {len(ib)} countries)")
    ax.set_xlabel("IB World Schools")
    ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    ax.margins(y=0.01)
    note(fig, SOURCE_NOTE.format("IB country pages (ibo.org/country/XX); Uganda (lighter bar) from IBYB third-party directory",
                                 "12 Dec 2026"))
    fig.savefig(FIG / "ib_schools_by_country.png"); plt.close(fig)


def ib_programmes(ib):
    d = ib.head(10).iloc[::-1]
    progs = [("pyp_schools", "PYP (primary)", BLUE), ("myp_schools", "MYP (middle)", ORANGE),
             ("dp_schools", "DP (diploma)", AQUA), ("cp_schools", "CP (career)", YELLOW)]
    fig, ax = plt.subplots(figsize=(8, 6))
    h = 0.2
    for i, (col, lab, c) in enumerate(progs):
        ax.barh([y + (i - 1.5) * h for y in range(len(d))], d[col], height=h * 0.9, color=c, label=lab)
    ax.set_yticks(range(len(d)), d["country"])
    ax.set_title("IB programmes offered: top 10 African countries")
    ax.set_xlabel("Schools offering the programme")
    ax.legend(frameon=False, loc="lower right")
    ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    note(fig, SOURCE_NOTE.format("IB country pages. A school can offer several programmes", "12 Dec 2026"))
    fig.savefig(FIG / "ib_programmes_top10.png"); plt.close(fig)


def ib_timeline(ib):
    d = ib.dropna(subset=["first_ib_teaching_year"]).sort_values("first_ib_teaching_year")
    years = d["first_ib_teaching_year"].astype(int)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.step(list(years) + [2026], list(range(1, len(years) + 1)) + [len(years)], where="post", color=BLUE, lw=2)
    for yr, n, c in zip(years, range(1, len(years) + 1), d["country"]):
        if c in {"Tanzania", "Egypt", "Kenya", "South Africa", "Nigeria", "Libya"}:
            ax.annotate(c, (yr, n), xytext=(-4, 6), textcoords="offset points", ha="right", fontsize=8, color=INK)
    ax.set_title("African countries with at least one IB school, by year IB teaching began")
    ax.set_ylabel("Countries (cumulative)")
    ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    note(fig, SOURCE_NOTE.format("'First teaching of the IB' year on IB country pages; 39 countries (Uganda year not available)",
                                 "12 Dec 2026"))
    fig.savefig(FIG / "ib_first_teaching_timeline.png"); plt.close(fig)


def ib_vs_cambridge(pen):
    d = pen.dropna(subset=["cambridge_igcse_schools_directory"])
    series = [("ib_schools_official", "IB World Schools (IB, Dec 2026)", BLUE),
              ("cambridge_igcse_schools_directory", "Cambridge IGCSE schools (directory, Nov 2026)", ORANGE),
              ("cambridge_a_level_schools_directory", "Cambridge A Level schools (directory, Nov 2026)", AQUA)]
    fig, ax = plt.subplots(figsize=(8, 4.8))
    w = 0.26
    for i, (col, lab, c) in enumerate(series):
        xs = [x + (i - 1) * w for x in range(len(d))]
        vals = pd.to_numeric(d[col], errors="coerce")
        ax.bar(xs, vals.fillna(0), width=w * 0.92, color=c, label=lab)
        for x, v in zip(xs, vals):
            ax.text(x, (0 if pd.isna(v) else v) + 1, "n/a" if pd.isna(v) else int(v), ha="center", fontsize=8, color=INK)
    ax.set_xticks(range(len(d)), d["country"])
    ax.set_title("IB vs Cambridge IGCSE and A Level schools, 3 countries")
    ax.set_ylabel("Schools")
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    note(fig, "Sources: IB country pages (12 Dec 2026); doris.school international-school directory (updated 17 Nov 2026). "
              "The directory lists international schools only, so Cambridge counts are a floor: Cambridge reported 360+ "
              "Nigerian schools in 2019.")
    fig.savefig(FIG / "ib_vs_cambridge_directory.png"); plt.close(fig)


def vs_national(pen):
    d = pen.dropna(subset=["national_secondary_schools"]).copy()
    d["cam_low"] = d["cambridge_per_1000_secondary_low"]
    d["cam_high"] = d["cambridge_per_1000_secondary_high"]
    fig, ax = plt.subplots(figsize=(8, 3.8))
    h = 0.35
    ys = range(len(d))
    ax.barh([y + h / 2 for y in ys], d["ib_per_1000_secondary_schools"], height=h * 0.9, color=BLUE,
            label="IB Diploma schools")
    ax.barh([y - h / 2 for y in ys], d["cam_low"].fillna(0), height=h * 0.9, color=ORANGE,
            label="Cambridge IGCSE schools (directory, 2026)")
    for y, (lo, hi, ibv) in enumerate(zip(d["cam_low"], d["cam_high"], d["ib_per_1000_secondary_schools"])):
        ax.text(ibv + 0.2, y + h / 2, f"{ibv:.2f}", va="center", fontsize=8, color=INK)
        if pd.isna(lo):
            ax.text(0.2, y - h / 2, "no Cambridge count", va="center", fontsize=8, color=INK2)
        else:
            lab = f"{lo:.1f}" + (f"  (up to {hi:.1f} using Cambridge's 2019 count of 360+)" if hi > lo else "")
            ax.text(lo + 0.2, y - h / 2, lab, va="center", fontsize=8, color=INK)
    ax.set_yticks(list(ys), d["country"])
    ax.set_xlabel("Schools per 1,000 secondary schools")
    ax.set_title("International curricula per 1,000 secondary schools; the rest teach the national curriculum")
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    ax.set_xlim(0, max(d["cam_high"].max(), 6) * 1.6)
    ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    note(fig, "Secondary schools: Kenya KNBS Economic Survey 2025 (2024, 10,755); Nigeria GRID3 2023 (23,550); "
              "Uganda MoES Abstract 2025 (7,466). IB: ibo.org country pages, Dec 2026.")
    fig.savefig(FIG / "international_vs_national_per_1000.png"); plt.close(fig)


def overview_vs_pages(ov):
    d = ov.sort_values("country_page_dec2026")
    fig, ax = plt.subplots(figsize=(8, 4))
    for y, (a, b) in enumerate(zip(d["overview_page_jul2026"], d["country_page_dec2026"])):
        ax.plot([a, b], [y, y], color=GRID, lw=2, zorder=1)
    ax.scatter(d["overview_page_jul2026"], range(len(d)), s=60, color=ORANGE, zorder=2,
               edgecolor="white", linewidth=2, label="IB Africa overview text (updated Jul 2026)")
    ax.scatter(d["country_page_dec2026"], range(len(d)), s=60, color=BLUE, zorder=3,
               edgecolor="white", linewidth=2, label="IB country page (read Dec 2026)")
    ax.set_yticks(range(len(d)), d["country"])
    ax.set_xlabel("IB World Schools")
    ax.set_title("The IB's own figures disagree: overview text vs country pages")
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    note(fig, SOURCE_NOTE.format("ibo.org/africa/overview and ibo.org/country/XX", "12 Dec 2026"))
    fig.savefig(FIG / "ib_overview_vs_country_pages.png"); plt.close(fig)


def market_2015():
    m = pd.read_csv(ROOT / "data" / "raw" / "market_context.csv")
    k = m[(m["metric"] == "English-medium international schools") & (m["scope"] != "Africa")]
    fig, ax = plt.subplots(figsize=(7, 3))
    ax.barh(k["scope"][::-1], k["value"][::-1], color=BLUE, height=0.6)
    for y, v in enumerate(k["value"][::-1]):
        ax.text(v + 2, y, int(v), va="center", fontsize=9, color=INK)
    ax.set_title("English-medium international schools, 2015 (ISC Research)")
    ax.set_xlabel("Schools")
    ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    note(fig, "Source: ISC Research via TIE, 20 May 2015. Africa total 722 schools; about 65% offered a British curriculum. OLD DATA.")
    fig.savefig(FIG / "isc_2015_international_schools.png"); plt.close(fig)


def summary_tables(ib, pen):
    top = ib.head(10)[["rank", "country", "ib_world_schools", "share_of_africa_ib_schools_pct", "dp_schools"]]
    top.to_csv(TAB / "top10_ib_countries.csv", index=False)
    cols = ["country", "ib_schools_official", "cambridge_igcse_schools_directory", "cambridge_schools_high",
            "national_secondary_schools", "ib_per_1000_secondary_schools", "cambridge_per_1000_secondary_low",
            "cambridge_per_1000_secondary_high", "cambridge_to_ib_ratio_low", "cambridge_to_ib_ratio_high",
            "national_curriculum_share_of_secondary_pct_lower_bound"]
    pen[cols].to_csv(TAB / "penetration_summary.csv", index=False)
    k = {
        "ib_schools_africa": int(ib["ib_world_schools"].sum()),
        "ib_countries_africa": len(ib),
        "ib_dp_schools_africa": int(ib["dp_schools"].sum()),
        "egypt_share_pct": float(ib.loc[ib.country == "Egypt", "share_of_africa_ib_schools_pct"].iloc[0]),
        "countries_with_one_ib_school": int((ib["ib_world_schools"] == 1).sum()),
        "countries_started_since_2015": int((ib["first_ib_teaching_year"] >= 2015).sum()),
    }
    pd.Series(k).to_csv(TAB / "key_figures.csv", header=["value"])
    return k


def main():
    FIG.mkdir(parents=True, exist_ok=True); TAB.mkdir(parents=True, exist_ok=True)
    ib = pd.read_csv(PROC / "africa_ib_schools_by_country.csv")
    pen = pd.read_csv(PROC / "ib_vs_cambridge_vs_national_focus_countries.csv")
    ov = pd.read_csv(PROC / "ib_overview_vs_country_pages.csv")
    ib_by_country(ib); ib_programmes(ib); ib_timeline(ib); ib_vs_cambridge(pen)
    vs_national(pen); overview_vs_pages(ov); market_2015()
    for k, v in summary_tables(ib, pen).items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()

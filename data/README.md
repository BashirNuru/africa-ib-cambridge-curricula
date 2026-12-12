# Data

## data/raw/ (hand-transcribed sources)

Each row has `source`, `source_url`, `source_date` and `retrieved_utc`. Where a row is weak, `data_quality` or `notes` says so.

| File | What it holds | Source | Date | Quality |
| --- | --- | --- | --- | --- |
| `ib_world_schools_by_country.csv` | IB World Schools, first-teaching year, and PYP/MYP/DP/CP counts for 40 African countries | IB country pages, `ibo.org/country/<ISO2>/` | Read 12 Dec 2026 (South Africa from a copy dated 11 Dec 2026) | Official. Uganda is third-party (IBYB): its IB page would not load |
| `ib_africa_overview_page.csv` | Figures stated in the IB's "IB in Africa" overview text | ibo.org/africa/overview | Page updated 2 Jul 2026 | Official, but out of step with the country pages |
| `cambridge_country_figures.csv` | Every Cambridge school or entry figure for an African country found in public sources | Cambridge facts and figures (2026); Guardian Nigeria (2019); The Anchor, Zimbabwe (2020); CambriLearn (2026) | 2019 to 2026 | **Partial and mostly old.** Cambridge does not publish counts by country |
| `international_school_directory_doris.csv` | International schools listed by curriculum: IB, British, American, IGCSE, A Level | doris.school | Updated 17 Nov to 7 Dec 2026 | Third-party directory of international schools only, so it undercounts Cambridge in local private schools |
| `national_school_counts.csv` | Total schools and secondary schools, the national-curriculum denominator | Kenya KNBS Economic Survey 2025; South Africa DBE School Realities 2025; Nigeria GRID3 2023; Uganda MoES Statistical Abstract 2025 | 2023 to 2025 | Official, except Nigeria (geospatial census via a third party). Egypt not found |
| `market_context.csv` | Figures from the two starting articles | ISC Research via TIE (May 2015) and ICEF Monitor (May 2025) | 2015, 2025 | **2015 data is old.** The ICEF article has no Africa figures |

## data/processed/ (built by `src/build_dataset.py`)

- `africa_ib_schools_by_country.csv`: IB counts with rank, region and share of Africa's IB schools.
- `africa_ib_schools_by_region.csv`: totals for North, West, Central, East and Southern Africa (this project's own grouping).
- `ib_vs_cambridge_vs_national_focus_countries.csv`: Egypt, Kenya, Nigeria, South Africa, Uganda and Zimbabwe, with IB, Cambridge (low and high) and national school counts, per-1,000 rates and Cambridge-to-IB ratios.
- `ib_overview_vs_country_pages.csv`: the IB's two sets of figures side by side.

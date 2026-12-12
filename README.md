# IB vs Cambridge IGCSE/A Level penetration in Africa: a data project

This project compares how far the **International Baccalaureate (IB)** and **Cambridge IGCSE / A Level** reach into
African school systems, and how both compare with the **national-curriculum** schools that teach almost every child.
It started from two articles (TIE, 2015, and ICEF Monitor, 2025). Those carry little country data, so the project adds the IB's
official country pages, every public Cambridge figure found, an international-school directory, and national school counts
from statistics agencies. Every number in `data/raw/` carries its source, URL, source date and retrieval date.

**Headline:** Africa has **219 IB World Schools in 40 countries** (IB country pages, December 2026). **Egypt alone has 53 (24%)**,
and 15 countries have just one. Where both can be counted the same way, Cambridge IGCSE schools outnumber IB schools in each
country: about 1.2 to 1 in Egypt, 2.5 to 1 in Kenya, and 13 to 1 or more in Nigeria. Both are tiny next to the national systems.
In Kenya there are about **1.4 IB Diploma schools and 3.9 Cambridge IGCSE schools per 1,000 secondary schools**. More than
99% of secondary schools in Kenya, Nigeria and Uganda teach only the national curriculum.

> **Read this before quoting any figure.** IB data is official and current. **Cambridge data is partial**, because Cambridge
> does not publish school counts by country. The project uses a third-party directory of international schools, which
> undercounts, and older Cambridge figures reported in the press (Nigeria 2019, Zimbabwe 2020). The 2015 ISC Research
> figures from the first article are **11 years old**.

## Key findings

| Finding | Figure | Source and date |
| --- | --- | --- |
| IB World Schools in Africa | 219 in 40 countries | IB country pages, 12 Dec 2026 |
| Schools offering the IB Diploma (DP) | 169 (PYP 105, MYP 92, CP 7) | IB country pages, 12 Dec 2026 |
| Largest IB countries | Egypt 53, Kenya 17, Morocco 16, Ghana 14, South Africa 12 | IB country pages, 12 Dec 2026 |
| North Africa's share of IB schools | 37% (81 schools in 5 countries) | Derived; this project's regions |
| Countries that started the IB since 2015 | 15 of 39 with a known year | IB "first teaching" year |
| Cambridge IGCSE vs IB, Egypt | 63 vs 53 (A Level 38) | doris.school Nov 2026; IB Dec 2026 |
| Cambridge IGCSE vs IB, Kenya | 42 vs 17 (A Level 36) | doris.school Nov 2026; IB Dec 2026 |
| Cambridge vs IB, Nigeria | 53 (directory, 2026) to 360+ (Cambridge, 2019) vs 4 | doris.school; Guardian Nigeria 2019; IB |
| Cambridge schools, Zimbabwe | about 124, vs 1 IB school | The Anchor (2020) citing Cambridge; IB |
| Kenya, per 1,000 secondary schools | IB DP 1.4; Cambridge IGCSE 3.9 | KNBS 2024 count of 10,755 |
| Nigeria, per 1,000 secondary schools | IB DP 0.08; Cambridge 2.2 to 15.3 | GRID3 2023 count of 23,550 |
| Uganda, per 1,000 secondary schools | IB DP 0.5; Cambridge not available | MoES 2025 count of 7,466 |
| South Africa, IB schools per 1,000 schools (all phases) | 0.5 | DBE 2025 count of 24,766 |
| Africa's English-medium international schools in 2015 | 722; about 65% British curriculum | ISC Research via TIE, May 2015 (**old**) |

### IB World Schools by country

![IB schools by country](reports/figures/ib_schools_by_country.png)

### IB vs Cambridge where both can be counted

![IB vs Cambridge](reports/figures/ib_vs_cambridge_directory.png)

Cambridge leads in all three countries. The gap is widest in Nigeria, where the anglophone, British-exam tradition favours
Cambridge (and Pearson Edexcel), and narrowest in Egypt, the IB's biggest African market.

### Against the national-curriculum sector

![Per 1,000 secondary schools](reports/figures/international_vs_national_per_1000.png)

The international curricula are a niche for wealthier private schools. One exception isn't shown here: **Mauritius** runs its
national School Certificate and Higher School Certificate with Cambridge, so Cambridge reach there is national.
Zimbabwe also has unusually deep Cambridge reach, with the highest Cambridge entries in sub-Saharan Africa as of 2020.

### Other charts

- `reports/figures/ib_programmes_top10.png`: PYP, MYP, DP and CP by country.
- `reports/figures/ib_first_teaching_timeline.png`: IB spread from Tanzania (1977) to Libya (2026).
- `reports/figures/ib_overview_vs_country_pages.png`: the IB's own overview text (July 2026) disagrees with its country pages. Egypt shows 31 vs 53.
- `reports/figures/isc_2015_international_schools.png`: the 2015 ISC figures (Egypt 183, Nigeria 129, Kenya 64).

## Caveats

1. **Cambridge country counts are not published.** The `cambridgeinternational.org` school finder is interactive and
   could not be read in bulk. Treat the Cambridge numbers as a range: the directory count is a floor, because it covers
   international schools only, and the press-reported Cambridge counts are older.
2. **Directory coverage varies.** doris.school shows no IGCSE count for South Africa and no A Level count for Nigeria.
   These are shown as missing, not zero.
3. **Denominators differ by country.** Kenya counts senior secondary schools (2024). Nigeria counts JSS/SSS from a 2023
   geospatial census. Uganda counts registered secondary schools (2025). South Africa has only an all-phase count (2025).
   Egypt's official count could not be read.
4. **"National-curriculum share" is a lower bound.** It assumes no overlap between IB and Cambridge schools, but many
   schools offer both. Some Cambridge schools also teach the national curriculum.
5. **IB programme cells.** A programme missing from a country page is recorded as 0. Uganda's figures come from IBYB.
6. **The two starting articles.** TIE (2015) gives continent-level ISC figures only. ICEF Monitor (2025) gives global
   figures and no African country data.

## Reproduce

```bash
pip install -r requirements.txt
make all          # build tables, draw figures, execute the notebook
```

## Layout

```
data/raw/          hand-transcribed source tables, one row per figure, with source + dates
data/processed/    joined and derived tables (src/build_dataset.py)
src/               build_dataset.py, analysis.py
notebooks/         analysis.ipynb (executed)
reports/figures/   7 PNG charts
reports/tables/    key figures, top-10 IB countries, penetration summary
```

## Sources

- International Baccalaureate, country pages `https://ibo.org/country/<ISO2>/` and "The IB in Africa" overview (https://ibo.org/africa/overview/), read 12 Dec 2026
- Cambridge International, facts and figures (https://www.cambridgeinternational.org/Images/556861-cambridge-facts-and-figures.pdf), 2026
- TIE, ISC Research on Africa's international schools (https://www.tieonline.com/article/1609/advertise_products_services.cfm), 20 May 2015
- ICEF Monitor, five-year growth of international schools (https://monitor.icef.com/2025/05/international-schools-segment-registers-impressive-five-year-growth-numbers/), 28 May 2025
- Guardian Nigeria, Cambridge statistics for Nigeria (https://guardian.ng/features/statistics-show-higher-nigerian-schools-embracing-cambridge-examination/), 5 Sep 2019
- The Anchor, Zimbabwe Cambridge entries (https://www.theanchor.co.zw/zim-has-highest-cambridge-international-exam-entries-in-sub-saharan-africa/), 5 Mar 2020
- doris.school country directories for Kenya, Nigeria, Egypt and South Africa, updated Nov to Dec 2026
- KNBS Economic Survey 2025 (via The Eastleigh Voice); DBE School Realities 2025; GRID3 Nigeria 2023 (via Veriv Africa); Uganda MoES Education Statistical Abstract 2025
- IBYB, IB World Schools in Uganda (https://www.ibyb.org/ib-world-schools-in-uganda)

Full URLs and dates for each figure are in `data/raw/`.

## Licence

MIT for code and derived tables. See [LICENSE](LICENSE).

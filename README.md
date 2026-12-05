# Gender Equality and Olympic Success

**BUSINFO 701 Group Project, University of Auckland, Quarter 4 2026**

A data analytics project for **Sport NZ / Women in Sport Aotearoa**. It combines Olympic results, World Bank economic data and the OECD Social Institutions and Gender Index (SIGI) to ask whether a country's wealth and its gender equality are linked to how well its women perform at the Summer Olympics, and where New Zealand stands among comparable countries.

![Women's-event medals per million people, Rio 2016, New Zealand's GDP-per-capita group](outputs/figures/q3_nz_gdp_group_ranking.png)

## Research questions and findings

| | Question | Datasets combined | Finding |
|---|---|---|---|
| **Q1** | In the 1996–2016 Summer Games, did countries with higher GDP per capita win more women's-event medals per million people? | Olympics + World Bank | Yes, but the link is weak. It is positive at every Games, yet most countries win no women's-event medals and countries of similar wealth perform very differently. |
| **Q2** | At Rio 2016, did countries with lower SIGI 2019 scores (less discrimination) win a higher share of their medals in women's events? | Olympics + SIGI | The relationship points the expected way but is weak and not statistically significant (64 medal-winning countries with a SIGI score). |
| **Q3** | Within New Zealand's GDP-per-capita group, which countries won the most women's-event medals per million people at Rio 2016, and how did their SIGI scores differ from New Zealand's? | Olympics + World Bank + SIGI | New Zealand won 11 women's-event medals (2.33 per million), second only to the Bahamas, whose rate rests on one medal. Denmark and Sweden have lower discrimination scores than New Zealand but lower medal rates, so SIGI does not explain New Zealand's result. |
| **Q4** | How did women's medal shares change between Rio 2016 and Paris 2024? | Web scraping (not combined) | Answered as a proposed method: a crawler for the Paris 2024 medal-winners page on Wikipedia, with a three-sport sample. |

## Data

| Dataset | Format | Source | Used for |
|---|---|---|---|
| Olympics Statistics (The Guardian) | CSV | [Kaggle](https://www.kaggle.com/datasets/the-guardian/olympic-games) | Medals, 1996–2012 (foundation dataset from the course list) |
| 120 Years of Olympic History (R. Griffin) | CSV | [Kaggle](https://www.kaggle.com/datasets/heesoo37/120-years-of-olympic-history-athletes-and-results) | Rio 2016 medals and the participant list for all six Games |
| World Bank Indicators: GDP per capita (constant 2015 US$) and population | JSON | [World Bank API](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.KD?format=json&date=1996:2016&per_page=20000) | Wealth and population, matched to each Games year |
| OECD Social Institutions and Gender Index 2019 | XML / CSV | [OECD Data Explorer archive, DF_SIGI2019](https://sdmx.oecd.org/archive/rest/data/OECD,DF_SIGI2019,1.0/all) | Overall SIGI and its four dimensions |
| List of 2024 Summer Olympics medal winners | HTML (scraped) | [Wikipedia](https://en.wikipedia.org/wiki/List_of_2024_Summer_Olympics_medal_winners) | Q4 sample only |

The datasets belong to their publishers and are included here only to make the analysis reproducible. Please cite the original sources above if you reuse them.

**Combined data store:** `data/final/olympics_gender.db` (SQLite). Its `master` table has 1,210 rows, one for every country that competed at each Summer Games from 1996 to 2016, with 22 fields. A CSV copy is in `data/final/master.csv`. Google Drive copy: [olympics_gender.db](INSERT_GOOGLE_DRIVE_LINK)

## How the data were combined

1. **Olympic data:** team medals counted once per country, event gender taken from the event (women's, men's or mixed/open) rather than the athlete, non-country delegations (IOA, ROT) removed, and countries that competed without winning kept with zero medals.
2. **Country codes:** a NOC-to-ISO3 table links Olympic codes to World Bank and OECD codes. Joining on codes rather than names avoids silent mismatches; for example, CHI is Chile as an Olympic code but the Channel Islands as an ISO3 code.
3. **World Bank:** aggregates such as *World* removed, and GDP per capita and population joined on ISO3 code and Games year.
4. **SIGI 2019:** one row per country, joined on ISO3 code.
5. **Rules:** missing GDP, population and SIGI values stay blank and are never set to zero. Women's medal share is women's-event medals divided by total medals, including mixed/open events.

## Repository structure

```
notebooks/
  701_group_project.ipynb    Technical Report: the full pipeline and analysis (run this)
  drafts/                    Each member's working notebooks
data/
  raw/                       Original downloads, unchanged
  processed/                 Cleaned outputs and data checks from each member
  reference/                 noc_iso3_codes.csv, the country-code table used in the final merge
  final/                     master.csv and olympics_gender.db
outputs/figures/             Charts from the Technical Report
reports/                     Business (professional) report
docs/                        Web scraping work log
```

## How to run

```
git clone https://github.com/skp-28/businfo701-olympics-gender.git
cd businfo701-olympics-gender
pip install -r requirements.txt
jupyter notebook notebooks/701_group_project.ipynb
```

Run all cells. Every input is in `data/`, and all paths are relative. Section 3 downloads one Wikipedia page; without an internet connection it loads the saved sample instead.

## Team and contributions

| Member | Contribution |
|---|---|
| **Prasad** | Project coordination, planning and the GitHub repository. Sourced and cleaned the World Bank data through its JSON API. Built the final country-code table and SIGI parsing used in the merge, combined all datasets into the SQLite data store, answered Q3, and assembled the Technical Report with Aileen. |
| **Aileen** | Sourced and cleaned both Olympic datasets: team-medal deduplication, event-gender classification, the participant list and the Guardian–Heesoo cross-check. Answered Q1 and Q2, and co-wrote the Technical Report (Sections 1 and 2). |
| **Harshini** | Sourced and cleaned SIGI 2019 from the OECD archive, built a country-code table covering all 210 participating NOCs, and ran the SIGI coverage checks that set Q2's sample. Co-wrote the Business Report. |
| **Courtenay** | Built the Paris 2024 web scraper and sample dataset, documented the scraping process, and wrote the Q4 and limitations material. Co-wrote the Business Report. |

---

This project was completed as university coursework. If you are a current student, please use it for reference only and follow your institution's academic integrity rules.

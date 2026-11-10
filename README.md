# Gender Equality and Olympic Success

BUSINFO 701 group project. Due **6 December 2026**.

**Client:** Sport NZ / Women in Sport Aotearoa

**Aim:** Assess whether countries with less gender discrimination in social institutions achieve stronger Olympic outcomes, particularly for women athletes, after accounting for national wealth and size.

## Research questions
1. _Q1 (to confirm)_
2. _Q2 (to confirm)_
3. _Q3 (to confirm)_
4. **Web scraping:** How do Paris 2024 results compare with earlier Games on the measures above?

## Data sources
| Dataset | Format | Source | Join key | Folder |
|---|---|---|---|---|
| Olympics Statistics (athlete events) | CSV | _add link_ | IOC NOC code | `data/raw/` |
| OECD SIGI (2019, 2023) | XML (SDMX-ML) | OECD Data Explorer API | ISO3 | `data/raw/` |
| World GDP and population | JSON | World Bank API (`NY.GDP.MKTP.CD`, `SP.POP.TOTL`) | ISO3 | `data/raw/` |
| IOC to ISO3 crosswalk | CSV | Built by team | IOC, ISO3 | `data/reference/` |
| Paris 2024 medallists | HTML (scraped) | Wikipedia | Country name / IOC | `data/raw/` |

## Repository structure
```
data/
  raw/          original downloads, never edited
  processed/    cleaned and merged outputs from the notebook
  reference/    crosswalk and lookup tables
notebooks/
  701_group_project.ipynb   final submission notebook
  drafts/                   personal working notebooks (one per member)
src/            reusable Python functions (loading, cleaning, scraping)
outputs/        figures and tables for the report
docs/           meeting notes and task allocation
```

## Setup
```
pip install -r requirements.txt
jupyter notebook
```

## Team
| Member | Role | Main sections |
|---|---|---|
| Prasad | Repo owner, data integration | _TBC_ |
| _Name_ | _Role_ | _TBC_ |
| _Name_ | _Role_ | _TBC_ |
| _Name_ | _Role_ | _TBC_ |

See `CONTRIBUTING.md` before your first commit.

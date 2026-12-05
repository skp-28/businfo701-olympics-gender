
### Dataset: OECD Social Institutions and Gender Index (SIGI) 2019

**Origin.** OECD Development Centre, SIGI 2019 dataflow DF_SIGI2019 (OECD Data Explorer - Archive, dataflow OECD:DF_SIGI2019(1.0), 'Unfiltered data in tabular text (CSV)'; API: https://sdmx.oecd.org/archive/rest/data/OECD,DF_SIGI2019,1.0/all), downloaded 2026-11-26
as the full unfiltered export (the same dataflow is also available as SDMX-ML XML). We used DF_SIGI2019 rather than DF_GIDDB2019 because it holds the final index
and its four dimension scores, which is what our questions need.

**Structure.** The raw file is in long format: 2820 observations with the fields
REGION, LOCATION, INCOME, VAR, TIME_PERIOD, OBS_VALUE. Each row is one country x one indicator. The country field is `LOCATION`
and the indicator field is `VAR`. Values are on a 0-100 scale; higher means MORE discrimination.

**Cleaning steps.**
1. Read the export (the notebook reads either the CSV or the XML version) without changing the raw file.
2. Kept the five measures we need (overall SIGI; discrimination in the family; restricted physical integrity;
   restricted access to productive and financial resources; restricted civil liberties), and the 2019 values only.
3. Checked for duplicate country-measure rows (none) and reshaped to one row per country (180 countries).
4. Did not estimate or fill missing values. 60 countries are missing the overall SIGI or at least one
   dimension; they are listed in sigi2019_missing_list.csv. 120 countries have an overall SIGI score.
5. Built a country-code table for the 210 NOCs that competed at the Summer Games 1996-2016,
   linking NOC codes to ISO3/World Bank codes and the OECD codes in the SIGI file. Most matched through
   the IOC column of a standard reference list; manual corrections were needed for Kosovo (World Bank XKX,
   not ISO), Montenegro, Singapore (IOC code changed to SGP in 2016), South Sudan and Marshall Islands, and
   for historical delegations (Serbia and Montenegro, Netherlands Antilles), which have no current code.
   Chinese Taipei (TWN) has no World Bank data. IOA and ROT are not countries and are excluded, as in
   the Olympic cleaning.
6. Manually checked New Zealand, the United States, the United Kingdom, Hong Kong, Puerto Rico (NOC PUR = ISO PRI)
   and Kosovo; all codes are correct.

**Feasibility.** Of the 85 countries that won medals at Rio 2016, 64 have an overall SIGI score,
and 38 of these won five or more medals. The New Zealand values matched the expected figures
(17, 22, 18, 4, 22).

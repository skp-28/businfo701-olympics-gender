"""Loaders for each source. Keep raw files untouched."""
import pandas as pd
import requests


def load_olympics(path="data/raw/athlete_events.csv"):
    return pd.read_csv(path)


def load_world_bank(indicator, date="2016:2024"):
    url = f"https://api.worldbank.org/v2/country/all/indicator/{indicator}"
    params = {"format": "json", "date": date, "per_page": 20000}
    meta, rows = requests.get(url, params=params, timeout=30).json()
    df = pd.json_normalize(rows)
    return df[["countryiso3code", "country.value", "date", "value"]]

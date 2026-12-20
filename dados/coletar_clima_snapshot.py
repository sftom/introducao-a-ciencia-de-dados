"""Gera dados/clima_agreste_2024-01.csv (Open-Meteo, CC BY 4.0), 3 cidades x 31 dias."""
import time, requests, pandas as pd
GEO = "https://geocoding-api.open-meteo.com/v1/search"
ARQ = "https://archive-api.open-meteo.com/v1/archive"
quadros = []
for nome in ["Garanhuns", "Caruaru", "Gravatá"]:
    r = requests.get(GEO, params={"name": nome, "count": 10, "language": "pt",
                                  "country_code": "BR"}, timeout=30).json()
    c = [x for x in r["results"] if x["name"] == nome and x.get("admin1") == "Pernambuco"][0]
    b = requests.get(ARQ, params={"latitude": c["latitude"], "longitude": c["longitude"],
        "start_date": "2024-01-01", "end_date": "2024-01-31",
        "daily": "temperature_2m_max,precipitation_sum",
        "timezone": "America/Recife"}, timeout=30).json()
    q = pd.DataFrame(b["daily"]); q["municipio"] = nome
    quadros.append(q); time.sleep(1)
pd.concat(quadros, ignore_index=True).rename(columns={"time": "data"}).to_csv(
    "dados/clima_agreste_2024-01.csv", index=False, encoding="utf-8")

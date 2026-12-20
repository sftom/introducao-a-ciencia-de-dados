"""Gera, a partir dos dados do IBGE já baixados, os arquivos usados nas aulas 9 e 10.

Entrada (produzida por obter_dados_agreste.py):
  municipios_agreste.json, populacao_2022_agreste.csv, pib_agreste.csv
Saída:
  indicadores_agreste_br.csv   CSV no padrão brasileiro (separador ';', decimal ',', Latin-1)
  indicadores_agreste.xlsx     planilha com 3 abas (populacao, pib, leia-me)
  agreste.db                   banco SQLite com 4 tabelas relacionadas

Os valores não são alterados: apenas o formato muda. O PIB per capita é um cálculo
didático (PIB de 2023 dividido pela população de 2022).
"""
import json
import sqlite3
from pathlib import Path

import pandas as pd

PASTA = Path(__file__).parent
municipios = json.loads((PASTA / "municipios_agreste.json").read_text(encoding="utf-8"))
pop = pd.read_csv(PASTA / "populacao_2022_agreste.csv", dtype={"codigo_ibge": str})
pib = pd.read_csv(PASTA / "pib_agreste.csv", dtype={"codigo_ibge": str})

# --- CSV padrão brasileiro -------------------------------------------------
ind = pop.drop(columns="ano").merge(pib.drop(columns=["ano", "municipio"]), on="codigo_ibge")
ind["pib_per_capita_rs"] = (ind["pib_mil_reais"] * 1000 / ind["populacao"]).round(2)
ind.to_csv(
    PASTA / "indicadores_agreste_br.csv",
    sep=";", decimal=",", index=False, encoding="latin-1",
)

# --- Planilha --------------------------------------------------------------
leia_me = pd.DataFrame(
    {
        "campo": ["fonte", "população", "PIB", "acesso", "observação"],
        "descrição": [
            "IBGE (API SIDRA)",
            "Censo Demográfico 2022, tabela 4709, variável 93, pessoas",
            "PIB dos Municípios, tabela 5938, variável 37, mil reais, ano 2023",
            "04/12/2026",
            "Apenas o formato foi alterado em relação à API.",
        ],
    }
)
with pd.ExcelWriter(PASTA / "indicadores_agreste.xlsx") as xl:
    pop.to_excel(xl, sheet_name="populacao", index=False)
    pib.to_excel(xl, sheet_name="pib", index=False)
    leia_me.to_excel(xl, sheet_name="leia-me", index=False)

# --- Banco SQLite ----------------------------------------------------------
db = PASTA / "agreste.db"
db.unlink(missing_ok=True)
con = sqlite3.connect(db)
con.executescript(
    """
    CREATE TABLE microrregiao (
        id   INTEGER PRIMARY KEY,
        nome TEXT NOT NULL
    );
    CREATE TABLE municipio (
        id             INTEGER PRIMARY KEY,
        nome           TEXT NOT NULL,
        microrregiao_id INTEGER NOT NULL REFERENCES microrregiao(id)
    );
    CREATE TABLE populacao (
        municipio_id INTEGER NOT NULL REFERENCES municipio(id),
        ano          INTEGER NOT NULL,
        habitantes   INTEGER NOT NULL,
        PRIMARY KEY (municipio_id, ano)
    );
    CREATE TABLE pib (
        municipio_id INTEGER NOT NULL REFERENCES municipio(id),
        ano          INTEGER NOT NULL,
        pib_mil_reais INTEGER NOT NULL,
        PRIMARY KEY (municipio_id, ano)
    );
    """
)
micros = {m["microrregiao"]["id"]: m["microrregiao"]["nome"] for m in municipios}
con.executemany("INSERT INTO microrregiao VALUES (?, ?)", sorted(micros.items()))
con.executemany(
    "INSERT INTO municipio VALUES (?, ?, ?)",
    [(m["id"], m["nome"], m["microrregiao"]["id"]) for m in municipios],
)
con.executemany(
    "INSERT INTO populacao VALUES (?, ?, ?)",
    [(int(r.codigo_ibge), int(r.ano), int(r.populacao)) for r in pop.itertuples()],
)
con.executemany(
    "INSERT INTO pib VALUES (?, ?, ?)",
    [(int(r.codigo_ibge), int(r.ano), int(r.pib_mil_reais)) for r in pib.itertuples()],
)
con.commit()
con.close()
print("Arquivos gerados em", PASTA)

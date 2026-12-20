"""Obtém os dados abertos do IBGE usados nas aulas 6 a 10 (municípios do Agreste de Pernambuco).

Fontes (acesso por API REST, sem chave):
  - API de Localidades: mesorregião 2603 (Agreste Pernambucano)
  - API SIDRA, tabela 4709 (Censo 2022, população residente, variável 93)
  - API SIDRA, tabela 5938 (PIB dos Municípios, PIB a preços correntes, variável 37)

Uso: python obter_dados_agreste.py
Gera, na mesma pasta: municipios_agreste.json, populacao_2022_agreste.csv, pib_agreste.csv
"""
import json
from pathlib import Path

import pandas as pd
import requests

PASTA = Path(__file__).parent
BASE_LOC = "https://servicodados.ibge.gov.br/api/v1/localidades"
BASE_SIDRA = "https://apisidra.ibge.gov.br/values"

# 1. Municípios da mesorregião (JSON aninhado, guardado sem alteração)
resp = requests.get(f"{BASE_LOC}/mesorregioes/2603/municipios", timeout=30)
resp.raise_for_status()
municipios = resp.json()
(PASTA / "municipios_agreste.json").write_text(
    json.dumps(municipios, ensure_ascii=False, indent=2), encoding="utf-8"
)
ids = ",".join(str(m["id"]) for m in municipios)


def sidra(tabela, variavel, periodo):
    url = f"{BASE_SIDRA}/t/{tabela}/n6/{ids}/v/{variavel}/p/{periodo}"
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    linhas = r.json()[1:]  # a primeira linha traz os rótulos das colunas
    return pd.DataFrame(
        {
            "codigo_ibge": [l["D1C"] for l in linhas],
            "municipio": [l["D1N"] for l in linhas],
            "ano": [int(l["D3C"]) for l in linhas],
            "valor": [l["V"] for l in linhas],
            "unidade": [l["MN"] for l in linhas],
        }
    )


# 2. População residente, Censo 2022
pop = sidra(4709, 93, 2022)
pop["valor"] = pd.to_numeric(pop["valor"], errors="coerce")
pop = pop.rename(columns={"valor": "populacao"}).drop(columns="unidade")
pop.to_csv(PASTA / "populacao_2022_agreste.csv", index=False, encoding="utf-8")

# 3. PIB a preços correntes (mil reais), último ano disponível na consulta
pib = sidra(5938, 37, 2023)
pib["valor"] = pd.to_numeric(pib["valor"], errors="coerce")
pib = pib.rename(columns={"valor": "pib_mil_reais"}).drop(columns="unidade")
pib.to_csv(PASTA / "pib_agreste.csv", index=False, encoding="utf-8")

print(len(municipios), "municípios;", len(pop), "linhas de população;", len(pib), "linhas de PIB")

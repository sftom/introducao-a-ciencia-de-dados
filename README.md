# Introdução à Ciência de Dados: material complementar

Material do livro **Introdução à Ciência de Dados**, de Mariana Alves da Costa e Sérgio Francisco Tavares de Oliveira Mendonça (Edição dos autores, Garanhuns, 2027).

Os laboratórios acompanham um projeto único: o perfil socioeconômico e climático dos municípios do Agreste de Pernambuco.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25436445.svg)](https://doi.org/10.5281/zenodo.25436445)

## Conteúdo

| Pasta ou arquivo | O que há |
| --- | --- |
| [`notebooks/`](notebooks/) | sete notebooks de laboratório, com células `# TODO` para completar |
| [`slides/`](slides/) | slides e roteiros de laboratório em PDF, por capítulo |
| [`dados/`](dados/) | arquivos de dados e os scripts que os coletam e preparam |
| `requirements.txt` | bibliotecas usadas |
| [`LEIAME.txt`](LEIAME.txt) | instruções de uso |

## Laboratórios no Google Colab

| Lab | Tema | Abrir |
| --- | --- | --- |
| 1 | Colab, NumPy e pandas | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sftom/introducao-a-ciencia-de-dados/blob/main/notebooks/lab-01-colab-numpy-pandas.ipynb) |
| 2 | Ingestão multiformato | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sftom/introducao-a-ciencia-de-dados/blob/main/notebooks/lab-02-ingestao-multiformato.ipynb) |
| 3 | API e web | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sftom/introducao-a-ciencia-de-dados/blob/main/notebooks/lab-03-api-e-web.ipynb) |
| 4 | Diagnóstico e valores ausentes | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sftom/introducao-a-ciencia-de-dados/blob/main/notebooks/lab-04-diagnostico-e-valores-ausentes.ipynb) |
| 5 | Limpeza, padronização e validação | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sftom/introducao-a-ciencia-de-dados/blob/main/notebooks/lab-05-limpeza-padronizacao-e-validacao.ipynb) |
| 6 | Visualização, narrativa e dashboard | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sftom/introducao-a-ciencia-de-dados/blob/main/notebooks/lab-06-visualizacao-narrativa-e-dashboard.ipynb) |
| 7 | Projeto integrador | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sftom/introducao-a-ciencia-de-dados/blob/main/notebooks/lab-07-projeto-integrador.ipynb) |

No Colab, o notebook pede os arquivos da pasta `dados/`. Baixe o repositório em **Code > Download ZIP** e envie os arquivos solicitados.

## No próprio computador

É preciso o Python 3.11 ou mais recente.

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1      # Linux e macOS: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

## Fontes dos dados

- População e PIB: IBGE, API SIDRA e API de Localidades.
- Clima: [Open-Meteo](https://open-meteo.com), CC BY 4.0.
- Página "Garanhuns": Wikipédia, CC BY-SA 4.0, cópia de 04/12/2026.
- `dados/agreste_sujo_simulado.csv` contém erros inseridos de propósito para fins didáticos e não é dado oficial.

## Licença

© 2027 Mariana Alves da Costa e Sérgio Francisco Tavares de Oliveira Mendonça. Material sob [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br). A licença não se aplica ao texto do livro nem aos dados de terceiros.

# Dashboard BI — F1 2026

Dashboard de Business Intelligence sobre a temporada 2026 da Fórmula 1,
construído com Python, SQL e Power BI. Projeto de portfólio de
**Bruno Lima** ([@bolima](https://github.com/bolima)) — Analista de Dados / BI.

## Cobertura

- **Temporada 2026 completa: etapas 1 a 23** (08/03/2026, Austrália — 06/12/2026, Abu Dhabi)
- **Campeão de pilotos:** Kimi Antonelli (Mercedes), 442 pontos
- **Campeã de construtores:** Mercedes, 736 pontos
- **Sprints:** 6 (China, Miami, Canadá, Grã-Bretanha, Holanda e Singapura)
- **22 carros** no grid (11 equipes, com a estreia da Cadillac)

## Estrutura

```
dashboard-bi-f1-2026/
├── README.md                  # este arquivo
├── data/
│   ├── races_2026.csv                       # calendário — 23 etapas
│   ├── race_results_2026.csv                # resultados das corridas — 506 linhas
│   ├── qualifying_results_2026.csv          # classificação — 501 linhas
│   ├── sprint_race_results_2026.csv         # corridas sprint — 132 linhas
│   ├── sprint_qualifying_results_2026.csv   # sprint qualifying — 128 linhas
│   ├── driver_standings_by_round_2026.csv   # pilotos por etapa — 526 linhas
│   ├── driver_standings_final_2026.csv      # pilotos, classificação final — 25 linhas
│   ├── constructor_standings_by_round_2026.csv  # equipes por etapa — 253 linhas
│   ├── constructor_standings_final_2026.csv     # equipes, classificação final — 11 linhas
│   ├── drivers_2026.csv                     # pilotos — 25 linhas
│   ├── constructors_2026.csv                # equipes — 11 linhas
│   ├── circuits_2026.csv                    # circuitos — 23 linhas
│   └── dicionario_dados.md                  # dicionário de dados em PT-BR
├── f1_2026_powerbi.xlsx       # gerado localmente pelo script (ver "Como reproduzir")
├── guia-power-bi.md           # passo a passo p/ montar o dashboard no Power BI Desktop
└── scripts/
    └── build_data.py          # baixa o F1DB e regenera todas as tabelas + o .xlsx
```

## Fonte dos dados

Os dados vêm do **[F1DB](https://github.com/f1db/f1db)**,
release **[v2026.23.0](https://github.com/f1db/f1db/releases/tag/v2026.23.0)**
(final de Abu Dhabi, etapa 23). Licença: **CC BY 4.0** — uso livre com atribuição.

> **Sem telemetria nesta primeira versão.** O F1DB não tem telemetria
> (velocidade, freio, acelerador, etc.). A telemetria virá numa v2 a partir do
> [OpenF1](https://openf1.org/) (API gratuita, cobertura 2023–2026).

## Como reproduzir

```bash
pip install pandas openpyxl
python scripts/build_data.py
```

O script baixa o dump CSV do F1DB v2026.23.0, filtra só a temporada 2026 e
regenera todos os arquivos em `data/` e o workbook `f1_2026_powerbi.xlsx`.

## Como usar no Power BI

1. Gere o workbook rodando `python scripts/build_data.py` (ou use os CSVs de `data/`).
   Depois, no **Power BI Desktop** → **Obter Dados** → **Excel** →
   selecione `f1_2026_powerbi.xlsx` e importe as abas que quiser
   (a aba `Dicionario` é só referência, não precisa importar).
2. Ou importe os CSVs de `data/` diretamente (**Obter Dados** → **Texto/CSV**).
3. Relacionamentos sugeridos (modelo estrela, `races_2026` no centro):
   - `race_results_2026[raceId]` → `races_2026[raceId]`
   - `race_results_2026[driverId]` → `drivers_2026[id]`
   - `race_results_2026[constructorId]` → `constructors_2026[id]`
   - `races_2026[circuitId]` → `circuits_2026[id]`
   - `driver_standings_by_round_2026[raceId]` → `races_2026[raceId]`
   - `constructor_standings_by_round_2026[raceId]` → `races_2026[raceId]`
4. Colunas de tempo (`timeMillis`, `q1Millis`, etc.) estão em milissegundos —
   no Power BI, divida por 1000 ou formate como duração.

Passo a passo completo, com as medidas DAX e os visuais das 3 páginas
(visão geral, evolução por etapa e comparação de pilotos):
ver **`guia-power-bi.md`**.

## Ideias de análises

- Evolução do campeonato por etapa (pilotos e equipes)
- Vitórias, poles e pódios por piloto/equipe
- Comparação de companheiros de equipe
- Desempenho por circuito e por tipo de pista
- Eficiência de pit stops e posições ganhas no grid

## Licença

- **Dados (F1DB):** CC BY 4.0 — © F1DB, ver https://github.com/f1db/f1db
- **Código e documentação deste repositório:** livre para uso, com crédito ao autor.

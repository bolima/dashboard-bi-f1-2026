#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build clean 2026-only F1 tables from the F1DB release, plus the Power BI workbook.

Fonte dos dados: F1DB v2026.23.0 (https://github.com/f1db/f1db/releases/tag/v2026.23.0)
Licença dos dados: CC BY 4.0 (https://github.com/f1db/f1db) — ver README.md

Uso (a partir da raiz do repositório):
    python scripts/build_data.py

Requer: pandas, openpyxl

O script baixa o dump CSV do F1DB, filtra só a temporada 2026 (etapas 1-23),
gera os CSVs limpos em data/, o dicionário de dados em PT-BR e o workbook
f1_2026_powerbi.xlsx (uma aba por tabela), pronto para importar no Power BI Desktop.
"""

import tempfile
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

RELEASE = "v2026.23.0"
CSV_URL = f"https://github.com/f1db/f1db/releases/download/{RELEASE}/f1db-csv.zip"
SEASON = 2026

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
XLSX_PATH = ROOT / "f1_2026_powerbi.xlsx"

RACE_RESULT_COLS = [
    "raceId", "year", "round", "positionDisplayOrder", "positionNumber",
    "positionText", "driverNumber", "driverId", "constructorId",
    "engineManufacturerId", "tyreManufacturerId", "sharedCar", "laps",
    "time", "timeMillis", "timePenalty", "timePenaltyMillis", "gap",
    "gapMillis", "gapLaps", "interval", "intervalMillis", "reasonRetired",
    "points", "polePosition", "qualificationPositionNumber",
    "qualificationPositionText", "gridPositionNumber", "gridPositionText",
    "positionsGained", "pitStops", "fastestLap", "driverOfTheDay", "grandSlam",
]
QUALIFYING_COLS = [
    "raceId", "year", "round", "positionDisplayOrder", "positionNumber",
    "positionText", "driverNumber", "driverId", "constructorId",
    "engineManufacturerId", "tyreManufacturerId", "time", "timeMillis",
    "q1", "q1Millis", "q2", "q2Millis", "q3", "q3Millis", "gap", "gapMillis",
    "interval", "intervalMillis", "laps",
]

# (descrição da tabela, {coluna: descrição em PT-BR})
DICTIONARY = {
    "races_2026": (
        "Calendário da temporada 2026: uma linha por etapa (23 corridas).",
        {
            "raceId": "Identificador da corrida (chave primária; igual ao id original do F1DB).",
            "year": "Ano da temporada (2026).",
            "round": "Número da etapa no calendário (1 a 23).",
            "date": "Data da corrida (AAAA-MM-DD).",
            "time": "Horário de início da corrida (UTC).",
            "grandPrixId": "Identificador do Grande Prêmio.",
            "officialName": "Nome oficial da prova.",
            "circuitId": "Identificador do circuito (chave para circuits_2026).",
            "circuitType": "Tipo de circuito (ex.: permanente, de rua).",
            "direction": "Sentido do traçado (horário / anti-horário).",
            "courseLength": "Comprimento de uma volta, em km.",
            "turns": "Número de curvas do circuito.",
            "laps": "Voltas disputadas na corrida.",
            "distance": "Distância total da corrida, em km.",
            "scheduledLaps": "Voltas previstas no regulamento.",
            "scheduledDistance": "Distância prevista, em km.",
            "sprintRaceDate": "Data da corrida sprint (vazio quando a etapa não teve sprint).",
            "sprintRaceLaps": "Voltas da corrida sprint.",
            "sprintRaceDistance": "Distância da corrida sprint, em km.",
        },
    ),
    "race_results_2026": (
        "Resultado de cada corrida: uma linha por piloto por etapa (506 linhas).",
        {
            "raceId": "Identificador da corrida (chave para races_2026).",
            "year": "Ano da temporada (2026).",
            "round": "Número da etapa (1 a 23).",
            "positionDisplayOrder": "Ordem de exibição da posição na classificação.",
            "positionNumber": "Posição numérica (1 = vencedor).",
            "positionText": "Posição como texto (ex.: '1'; 'R' indica abandono).",
            "driverNumber": "Número do carro do piloto.",
            "driverId": "Identificador do piloto (chave para drivers_2026).",
            "constructorId": "Identificador da equipe (chave para constructors_2026).",
            "engineManufacturerId": "Identificador do fabricante do motor.",
            "tyreManufacturerId": "Identificador do fabricante dos pneus.",
            "sharedCar": "Se o carro foi compartilhado por dois pilotos (true/false).",
            "laps": "Voltas completadas pelo piloto.",
            "time": "Tempo total de prova (ou tempo do vencedor + gap).",
            "timeMillis": "Tempo total em milissegundos.",
            "timePenalty": "Penalidade de tempo aplicada.",
            "timePenaltyMillis": "Penalidade de tempo em milissegundos.",
            "gap": "Diferença para o vencedor.",
            "gapMillis": "Diferença para o vencedor em milissegundos.",
            "gapLaps": "Diferença em voltas (quando o piloto tomou volta(s)).",
            "interval": "Diferença para o carro à frente.",
            "intervalMillis": "Diferença para o carro à frente em milissegundos.",
            "reasonRetired": "Motivo do abandono, quando houver.",
            "points": "Pontos marcados na corrida.",
            "polePosition": "Se largou da pole position (true/false).",
            "qualificationPositionNumber": "Posição numérica na classificação.",
            "qualificationPositionText": "Posição na classificação como texto.",
            "gridPositionNumber": "Posição numérica no grid de largada.",
            "gridPositionText": "Posição no grid como texto.",
            "positionsGained": "Posições ganhas em relação ao grid.",
            "pitStops": "Número de pit stops.",
            "fastestLap": "Se fez a volta mais rápida da corrida (true/false).",
            "driverOfTheDay": "Se foi eleito Piloto do Dia (true/false).",
            "grandSlam": "Se fez pole + vitória + volta mais rápida + liderou todas as voltas.",
        },
    ),
    "qualifying_results_2026": (
        "Resultado da classificação (qualifying): uma linha por piloto por etapa (501 linhas).",
        {
            "raceId": "Identificador da corrida (chave para races_2026).",
            "year": "Ano da temporada (2026).",
            "round": "Número da etapa (1 a 23).",
            "positionDisplayOrder": "Ordem de exibição da posição.",
            "positionNumber": "Posição numérica na classificação.",
            "positionText": "Posição como texto.",
            "driverNumber": "Número do carro do piloto.",
            "driverId": "Identificador do piloto (chave para drivers_2026).",
            "constructorId": "Identificador da equipe (chave para constructors_2026).",
            "engineManufacturerId": "Identificador do fabricante do motor.",
            "tyreManufacturerId": "Identificador do fabricante dos pneus.",
            "time": "Melhor tempo da classificação.",
            "timeMillis": "Melhor tempo em milissegundos.",
            "q1": "Tempo no Q1.",
            "q1Millis": "Tempo no Q1 em milissegundos.",
            "q2": "Tempo no Q2.",
            "q2Millis": "Tempo no Q2 em milissegundos.",
            "q3": "Tempo no Q3.",
            "q3Millis": "Tempo no Q3 em milissegundos.",
            "gap": "Diferença para a pole.",
            "gapMillis": "Diferença para a pole em milissegundos.",
            "interval": "Diferença para o piloto à frente.",
            "intervalMillis": "Diferença para o piloto à frente em milissegundos.",
            "laps": "Voltas completadas na classificação.",
        },
    ),
    "sprint_race_results_2026": (
        "Resultado das corridas sprint: uma linha por piloto por sprint (132 linhas, 6 sprints).",
        {
            "raceId": "Identificador da corrida (chave para races_2026).",
            "year": "Ano da temporada (2026).",
            "round": "Número da etapa (2, 4, 5, 9, 12 ou 17).",
            "positionDisplayOrder": "Ordem de exibição da posição.",
            "positionNumber": "Posição numérica (1 = vencedor).",
            "positionText": "Posição como texto.",
            "driverNumber": "Número do carro do piloto.",
            "driverId": "Identificador do piloto (chave para drivers_2026).",
            "constructorId": "Identificador da equipe (chave para constructors_2026).",
            "engineManufacturerId": "Identificador do fabricante do motor.",
            "tyreManufacturerId": "Identificador do fabricante dos pneus.",
            "sharedCar": "Se o carro foi compartilhado por dois pilotos (true/false).",
            "laps": "Voltas completadas.",
            "time": "Tempo total da sprint.",
            "timeMillis": "Tempo total em milissegundos.",
            "timePenalty": "Penalidade de tempo aplicada.",
            "timePenaltyMillis": "Penalidade de tempo em milissegundos.",
            "gap": "Diferença para o vencedor.",
            "gapMillis": "Diferença para o vencedor em milissegundos.",
            "gapLaps": "Diferença em voltas.",
            "interval": "Diferença para o carro à frente.",
            "intervalMillis": "Diferença para o carro à frente em milissegundos.",
            "reasonRetired": "Motivo do abandono, quando houver.",
            "points": "Pontos marcados na sprint.",
            "polePosition": "Se largou da pole da sprint (true/false).",
            "qualificationPositionNumber": "Posição numérica no sprint qualifying.",
            "qualificationPositionText": "Posição no sprint qualifying como texto.",
            "gridPositionNumber": "Posição numérica no grid da sprint.",
            "gridPositionText": "Posição no grid da sprint como texto.",
            "positionsGained": "Posições ganhas em relação ao grid.",
            "pitStops": "Número de pit stops.",
            "fastestLap": "Se fez a volta mais rápida da sprint (true/false).",
            "driverOfTheDay": "Se foi eleito Piloto do Dia (true/false).",
            "grandSlam": "Se fez pole + vitória + volta mais rápida + liderou todas as voltas.",
        },
    ),
    "sprint_qualifying_results_2026": (
        "Resultado do sprint qualifying: uma linha por piloto por sprint (128 linhas).",
        {
            "raceId": "Identificador da corrida (chave para races_2026).",
            "year": "Ano da temporada (2026).",
            "round": "Número da etapa (2, 4, 5, 9, 12 ou 17).",
            "positionDisplayOrder": "Ordem de exibição da posição.",
            "positionNumber": "Posição numérica.",
            "positionText": "Posição como texto.",
            "driverNumber": "Número do carro do piloto.",
            "driverId": "Identificador do piloto (chave para drivers_2026).",
            "constructorId": "Identificador da equipe (chave para constructors_2026).",
            "engineManufacturerId": "Identificador do fabricante do motor.",
            "tyreManufacturerId": "Identificador do fabricante dos pneus.",
            "time": "Melhor tempo do sprint qualifying.",
            "timeMillis": "Melhor tempo em milissegundos.",
            "q1": "Tempo no SQ1.",
            "q1Millis": "Tempo no SQ1 em milissegundos.",
            "q2": "Tempo no SQ2.",
            "q2Millis": "Tempo no SQ2 em milissegundos.",
            "q3": "Tempo no SQ3.",
            "q3Millis": "Tempo no SQ3 em milissegundos.",
            "gap": "Diferença para a pole.",
            "gapMillis": "Diferença para a pole em milissegundos.",
            "interval": "Diferença para o piloto à frente.",
            "intervalMillis": "Diferença para o piloto à frente em milissegundos.",
            "laps": "Voltas completadas no sprint qualifying.",
        },
    ),
    "driver_standings_by_round_2026": (
        "Classificação de pilotos após cada etapa: uma linha por piloto por etapa (526 linhas).",
        {
            "raceId": "Identificador da corrida (chave para races_2026).",
            "year": "Ano da temporada (2026).",
            "round": "Número da etapa (1 a 23).",
            "positionDisplayOrder": "Ordem de exibição da posição.",
            "positionNumber": "Posição no campeonato após a etapa.",
            "positionText": "Posição como texto.",
            "driverId": "Identificador do piloto (chave para drivers_2026).",
            "points": "Pontos acumulados no campeonato após a etapa.",
            "positionsGained": "Posições ganhas no campeonato em relação à etapa anterior.",
            "championshipWon": "Se o piloto garantiu o título nesta etapa (true/false).",
        },
    ),
    "driver_standings_final_2026": (
        "Classificação final de pilotos de 2026 (25 pilotos). Campeão: Kimi Antonelli, 442 pontos.",
        {
            "year": "Ano da temporada (2026).",
            "positionDisplayOrder": "Ordem de exibição da posição.",
            "positionNumber": "Posição final no campeonato.",
            "positionText": "Posição como texto.",
            "driverId": "Identificador do piloto (chave para drivers_2026).",
            "points": "Pontos totais no campeonato.",
            "championshipWon": "Se foi o campeão da temporada (true/false).",
        },
    ),
    "constructor_standings_by_round_2026": (
        "Classificação de equipes após cada etapa: uma linha por equipe por etapa (253 linhas).",
        {
            "raceId": "Identificador da corrida (chave para races_2026).",
            "year": "Ano da temporada (2026).",
            "round": "Número da etapa (1 a 23).",
            "positionDisplayOrder": "Ordem de exibição da posição.",
            "positionNumber": "Posição no campeonato após a etapa.",
            "positionText": "Posição como texto.",
            "constructorId": "Identificador da equipe (chave para constructors_2026).",
            "engineManufacturerId": "Identificador do fabricante do motor.",
            "points": "Pontos acumulados no campeonato após a etapa.",
            "positionsGained": "Posições ganhas no campeonato em relação à etapa anterior.",
            "championshipWon": "Se a equipe garantiu o título nesta etapa (true/false).",
        },
    ),
    "constructor_standings_final_2026": (
        "Classificação final de equipes de 2026 (11 equipes). Campeã: Mercedes, 736 pontos.",
        {
            "year": "Ano da temporada (2026).",
            "positionDisplayOrder": "Ordem de exibição da posição.",
            "positionNumber": "Posição final no campeonato.",
            "positionText": "Posição como texto.",
            "constructorId": "Identificador da equipe (chave para constructors_2026).",
            "engineManufacturerId": "Identificador do fabricante do motor.",
            "points": "Pontos totais no campeonato.",
            "championshipWon": "Se foi a equipe campeã da temporada (true/false).",
        },
    ),
    "drivers_2026": (
        "Pilotos que disputaram a temporada 2026 (25 pilotos). Totais são da carreira inteira, não só de 2026.",
        {
            "id": "Identificador do piloto (chave primária).",
            "name": "Nome usado como identificador (ex.: kimi-antonelli).",
            "firstName": "Primeiro nome.",
            "lastName": "Sobrenome.",
            "fullName": "Nome completo.",
            "abbreviation": "Sigla de 3 letras (ex.: ANT).",
            "permanentNumber": "Número permanente do piloto.",
            "dateOfBirth": "Data de nascimento.",
            "placeOfBirth": "Local de nascimento.",
            "nationality": "Nacionalidade (nome do país).",
            "bestChampionshipPosition": "Melhor posição final em um campeonato (carreira).",
            "totalRaceEntries": "Total de GPs inscritos (carreira).",
            "totalRaceStarts": "Total de largadas (carreira).",
            "totalRaceWins": "Total de vitórias (carreira).",
            "totalPodiums": "Total de pódios (carreira).",
            "totalPolePositions": "Total de pole positions (carreira).",
            "totalFastestLaps": "Total de voltas mais rápidas (carreira).",
            "totalPoints": "Total de pontos (carreira).",
        },
    ),
    "constructors_2026": (
        "Equipes que disputaram a temporada 2026 (11 equipes). Totais são da história da equipe, não só de 2026.",
        {
            "id": "Identificador da equipe (chave primária).",
            "name": "Nome usado como identificador (ex.: mercedes).",
            "fullName": "Nome completo da equipe.",
            "country": "País de origem da equipe.",
            "bestChampionshipPosition": "Melhor posição final em um campeonato (história).",
            "totalChampionshipWins": "Total de títulos de construtores (história).",
            "totalRaceEntries": "Total de GPs inscritos (história).",
            "totalRaceStarts": "Total de largadas (história).",
            "totalRaceWins": "Total de vitórias (história).",
            "totalPodiums": "Total de pódios (história).",
            "totalPolePositions": "Total de pole positions (história).",
            "totalFastestLaps": "Total de voltas mais rápidas (história).",
            "totalPoints": "Total de pontos (história).",
        },
    ),
    "circuits_2026": (
        "Circuitos da temporada 2026 (23 circuitos, um por etapa).",
        {
            "id": "Identificador do circuito (chave primária).",
            "name": "Nome usado como identificador (ex.: interlagos).",
            "fullName": "Nome completo do circuito.",
            "type": "Tipo de circuito (ex.: permanente, de rua).",
            "direction": "Sentido do traçado (horário / anti-horário).",
            "placeName": "Cidade/região onde fica o circuito.",
            "country": "País do circuito.",
            "latitude": "Latitude.",
            "longitude": "Longitude.",
            "length": "Comprimento de uma volta, em km.",
            "turns": "Número de curvas.",
            "totalRacesHeld": "Total de GPs já disputados no circuito (história).",
        },
    ),
}


def _read_csv(path):
    return pd.read_csv(path, low_memory=False)


def _write_xlsx(tables):
    """Write the workbook: one sheet per table + dictionary sheet."""
    sheet_names = {
        "races_2026": "races_2026",
        "race_results_2026": "race_results_2026",
        "qualifying_results_2026": "qualifying_results_2026",
        "sprint_race_results_2026": "sprint_race_results_2026",
        "sprint_qualifying_results_2026": "sprint_qualifying_results_2026",
        "driver_standings_by_round_2026": "driver_standings_round_2026",
        "driver_standings_final_2026": "driver_standings_final_2026",
        "constructor_standings_by_round_2026": "constr_standings_round_2026",
        "constructor_standings_final_2026": "constr_standings_final_2026",
        "drivers_2026": "drivers_2026",
        "constructors_2026": "constructors_2026",
        "circuits_2026": "circuits_2026",
    }
    with pd.ExcelWriter(XLSX_PATH, engine="openpyxl") as writer:
        for table, df in tables.items():
            sheet = sheet_names[table]
            df.to_excel(writer, sheet_name=sheet, index=False)
            ws = writer.sheets[sheet]
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions
            for col in ws.columns:
                letter = col[0].column_letter
                width = max(
                    len(str(c.value)) if c.value is not None else 0
                    for c in col
                )
                ws.column_dimensions[letter].width = min(max(width + 2, 11), 45)
        # Dictionary sheet
        rows = [
            (t, c, d)
            for t, (_, cols) in DICTIONARY.items()
            for c, d in cols.items()
        ]
        dic = pd.DataFrame(rows, columns=["Tabela", "Coluna", "Descrição"])
        dic.to_excel(writer, sheet_name="Dicionario", index=False)
        ws = writer.sheets["Dicionario"]
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        ws.column_dimensions["A"].width = 32
        ws.column_dimensions["B"].width = 28
        ws.column_dimensions["C"].width = 90


def _write_dictionary_md():
    lines = [
        "# Dicionário de dados — F1 2026",
        "",
        "Tabelas da temporada 2026 da Fórmula 1, fonte F1DB "
        f"{RELEASE} (licença CC BY 4.0). Nomes de colunas em inglês, como no F1DB; "
        "descrições em português.",
        "",
    ]
    for table, (desc, cols) in DICTIONARY.items():
        lines.append(f"## {table}")
        lines.append("")
        lines.append(desc)
        lines.append("")
        lines.append("| Coluna | Descrição |")
        lines.append("|---|---|")
        for col, d in cols.items():
            lines.append(f"| `{col}` | {d} |")
        lines.append("")
    (DATA_DIR / "dicionario_dados.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        zip_path = Path(tmp) / "f1db-csv.zip"
        print(f"Baixando {CSV_URL} ...")
        urllib.request.urlretrieve(CSV_URL, zip_path)
        with zipfile.ZipFile(zip_path) as zf:
            zf.extractall(tmp)
        raw = Path(tmp)

        countries = _read_csv(raw / "f1db-countries.csv")[["id", "name"]]
        country_by_id = dict(zip(countries["id"], countries["name"]))

        races = _read_csv(raw / "f1db-races.csv")
        races26 = races[races["year"] == SEASON].copy()
        races26 = races26.rename(columns={"id": "raceId"})
        races26 = races26[
            [
                "raceId", "year", "round", "date", "time", "grandPrixId",
                "officialName", "circuitId", "circuitType", "direction",
                "courseLength", "turns", "laps", "distance", "scheduledLaps",
                "scheduledDistance", "sprintRaceDate", "sprintRaceLaps",
                "sprintRaceDistance",
            ]
        ].sort_values("round")

        def season_table(fname, cols=None):
            df = _read_csv(raw / fname)
            df = df[df["year"] == SEASON].copy()
            if cols:
                df = df[cols]
            return df

        race_results = season_table(
            "f1db-races-race-results.csv", RACE_RESULT_COLS
        ).sort_values(["round", "positionDisplayOrder"])
        qualifying = season_table(
            "f1db-races-qualifying-results.csv", QUALIFYING_COLS
        ).sort_values(["round", "positionDisplayOrder"])
        sprint_race = season_table(
            "f1db-races-sprint-race-results.csv", RACE_RESULT_COLS
        ).sort_values(["round", "positionDisplayOrder"])
        sprint_quali = season_table(
            "f1db-races-sprint-qualifying-results.csv", QUALIFYING_COLS
        ).sort_values(["round", "positionDisplayOrder"])
        drv_stand_round = season_table(
            "f1db-races-driver-standings.csv"
        ).sort_values(["round", "positionDisplayOrder"])
        con_stand_round = season_table(
            "f1db-races-constructor-standings.csv"
        ).sort_values(["round", "positionDisplayOrder"])

        drv_stand_final = _read_csv(
            raw / "f1db-seasons-driver-standings.csv"
        )
        drv_stand_final = drv_stand_final[
            drv_stand_final["year"] == SEASON
        ].sort_values("positionDisplayOrder")
        con_stand_final = _read_csv(
            raw / "f1db-seasons-constructor-standings.csv"
        )
        con_stand_final = con_stand_final[
            con_stand_final["year"] == SEASON
        ].sort_values("positionDisplayOrder")

        drivers = _read_csv(raw / "f1db-drivers.csv")
        drv_ids = set(race_results["driverId"]) | set(
            drv_stand_final["driverId"]
        )
        drivers26 = drivers[drivers["id"].isin(drv_ids)].copy()
        drivers26["nationality"] = drivers26[
            "nationalityCountryId"
        ].map(country_by_id)
        drivers26 = drivers26[
            [
                "id", "name", "firstName", "lastName", "fullName",
                "abbreviation", "permanentNumber", "dateOfBirth",
                "placeOfBirth", "nationality", "bestChampionshipPosition",
                "totalRaceEntries", "totalRaceStarts", "totalRaceWins",
                "totalPodiums", "totalPolePositions", "totalFastestLaps",
                "totalPoints",
            ]
        ].sort_values("fullName")

        constructors = _read_csv(raw / "f1db-constructors.csv")
        con_ids = set(race_results["constructorId"]) | set(
            con_stand_final["constructorId"]
        )
        constructors26 = constructors[constructors["id"].isin(con_ids)].copy()
        constructors26["country"] = constructors26["countryId"].map(
            country_by_id
        )
        constructors26 = constructors26[
            [
                "id", "name", "fullName", "country",
                "bestChampionshipPosition", "totalChampionshipWins",
                "totalRaceEntries", "totalRaceStarts", "totalRaceWins",
                "totalPodiums", "totalPolePositions", "totalFastestLaps",
                "totalPoints",
            ]
        ].sort_values("fullName")

        circuits = _read_csv(raw / "f1db-circuits.csv")
        circuits26 = circuits[circuits["id"].isin(set(races26["circuitId"]))].copy()
        circuits26["country"] = circuits26["countryId"].map(country_by_id)
        circuits26 = circuits26[
            [
                "id", "name", "fullName", "type", "direction", "placeName",
                "country", "latitude", "longitude", "length", "turns",
                "totalRacesHeld",
            ]
        ].sort_values("fullName")

        tables = {
            "races_2026": races26,
            "race_results_2026": race_results,
            "qualifying_results_2026": qualifying,
            "sprint_race_results_2026": sprint_race,
            "sprint_qualifying_results_2026": sprint_quali,
            "driver_standings_by_round_2026": drv_stand_round,
            "driver_standings_final_2026": drv_stand_final,
            "constructor_standings_by_round_2026": con_stand_round,
            "constructor_standings_final_2026": con_stand_final,
            "drivers_2026": drivers26,
            "constructors_2026": constructors26,
            "circuits_2026": circuits26,
        }
        for name, df in tables.items():
            df.to_csv(DATA_DIR / f"{name}.csv", index=False, encoding="utf-8")
            print(f"{name}.csv: {len(df)} linhas x {len(df.columns)} colunas")

        _write_dictionary_md()
        _write_xlsx(tables)
        print(f"Workbook: {XLSX_PATH} ({XLSX_PATH.stat().st_size/1024:.0f} KB)")
        print("OK — tabelas 2026 geradas a partir do F1DB", RELEASE)


if __name__ == "__main__":
    main()

# Dicionário de dados — F1 2026

Tabelas da temporada 2026 da Fórmula 1, fonte F1DB v2026.23.0 (licença CC BY 4.0). Nomes de colunas em inglês, como no F1DB; descrições em português.

## races_2026

Calendário da temporada 2026: uma linha por etapa (23 corridas).

| Coluna | Descrição |
|---|---|
| `raceId` | Identificador da corrida (chave primária; igual ao id original do F1DB). |
| `year` | Ano da temporada (2026). |
| `round` | Número da etapa no calendário (1 a 23). |
| `date` | Data da corrida (AAAA-MM-DD). |
| `time` | Horário de início da corrida (UTC). |
| `grandPrixId` | Identificador do Grande Prêmio. |
| `officialName` | Nome oficial da prova. |
| `circuitId` | Identificador do circuito (chave para circuits_2026). |
| `circuitType` | Tipo de circuito (ex.: permanente, de rua). |
| `direction` | Sentido do traçado (horário / anti-horário). |
| `courseLength` | Comprimento de uma volta, em km. |
| `turns` | Número de curvas do circuito. |
| `laps` | Voltas disputadas na corrida. |
| `distance` | Distância total da corrida, em km. |
| `scheduledLaps` | Voltas previstas no regulamento. |
| `scheduledDistance` | Distância prevista, em km. |
| `sprintRaceDate` | Data da corrida sprint (vazio quando a etapa não teve sprint). |
| `sprintRaceLaps` | Voltas da corrida sprint. |
| `sprintRaceDistance` | Distância da corrida sprint, em km. |

## race_results_2026

Resultado de cada corrida: uma linha por piloto por etapa (506 linhas).

| Coluna | Descrição |
|---|---|
| `raceId` | Identificador da corrida (chave para races_2026). |
| `year` | Ano da temporada (2026). |
| `round` | Número da etapa (1 a 23). |
| `positionDisplayOrder` | Ordem de exibição da posição na classificação. |
| `positionNumber` | Posição numérica (1 = vencedor). |
| `positionText` | Posição como texto (ex.: '1'; 'R' indica abandono). |
| `driverNumber` | Número do carro do piloto. |
| `driverId` | Identificador do piloto (chave para drivers_2026). |
| `constructorId` | Identificador da equipe (chave para constructors_2026). |
| `engineManufacturerId` | Identificador do fabricante do motor. |
| `tyreManufacturerId` | Identificador do fabricante dos pneus. |
| `sharedCar` | Se o carro foi compartilhado por dois pilotos (true/false). |
| `laps` | Voltas completadas pelo piloto. |
| `time` | Tempo total de prova (ou tempo do vencedor + gap). |
| `timeMillis` | Tempo total em milissegundos. |
| `timePenalty` | Penalidade de tempo aplicada. |
| `timePenaltyMillis` | Penalidade de tempo em milissegundos. |
| `gap` | Diferença para o vencedor. |
| `gapMillis` | Diferença para o vencedor em milissegundos. |
| `gapLaps` | Diferença em voltas (quando o piloto tomou volta(s)). |
| `interval` | Diferença para o carro à frente. |
| `intervalMillis` | Diferença para o carro à frente em milissegundos. |
| `reasonRetired` | Motivo do abandono, quando houver. |
| `points` | Pontos marcados na corrida. |
| `polePosition` | Se largou da pole position (true/false). |
| `qualificationPositionNumber` | Posição numérica na classificação. |
| `qualificationPositionText` | Posição na classificação como texto. |
| `gridPositionNumber` | Posição numérica no grid de largada. |
| `gridPositionText` | Posição no grid como texto. |
| `positionsGained` | Posições ganhas em relação ao grid. |
| `pitStops` | Número de pit stops. |
| `fastestLap` | Se fez a volta mais rápida da corrida (true/false). |
| `driverOfTheDay` | Se foi eleito Piloto do Dia (true/false). |
| `grandSlam` | Se fez pole + vitória + volta mais rápida + liderou todas as voltas. |

## qualifying_results_2026

Resultado da classificação (qualifying): uma linha por piloto por etapa (501 linhas).

| Coluna | Descrição |
|---|---|
| `raceId` | Identificador da corrida (chave para races_2026). |
| `year` | Ano da temporada (2026). |
| `round` | Número da etapa (1 a 23). |
| `positionDisplayOrder` | Ordem de exibição da posição. |
| `positionNumber` | Posição numérica na classificação. |
| `positionText` | Posição como texto. |
| `driverNumber` | Número do carro do piloto. |
| `driverId` | Identificador do piloto (chave para drivers_2026). |
| `constructorId` | Identificador da equipe (chave para constructors_2026). |
| `engineManufacturerId` | Identificador do fabricante do motor. |
| `tyreManufacturerId` | Identificador do fabricante dos pneus. |
| `time` | Melhor tempo da classificação. |
| `timeMillis` | Melhor tempo em milissegundos. |
| `q1` | Tempo no Q1. |
| `q1Millis` | Tempo no Q1 em milissegundos. |
| `q2` | Tempo no Q2. |
| `q2Millis` | Tempo no Q2 em milissegundos. |
| `q3` | Tempo no Q3. |
| `q3Millis` | Tempo no Q3 em milissegundos. |
| `gap` | Diferença para a pole. |
| `gapMillis` | Diferença para a pole em milissegundos. |
| `interval` | Diferença para o piloto à frente. |
| `intervalMillis` | Diferença para o piloto à frente em milissegundos. |
| `laps` | Voltas completadas na classificação. |

## sprint_race_results_2026

Resultado das corridas sprint: uma linha por piloto por sprint (132 linhas, 6 sprints).

| Coluna | Descrição |
|---|---|
| `raceId` | Identificador da corrida (chave para races_2026). |
| `year` | Ano da temporada (2026). |
| `round` | Número da etapa (2, 4, 5, 9, 12 ou 17). |
| `positionDisplayOrder` | Ordem de exibição da posição. |
| `positionNumber` | Posição numérica (1 = vencedor). |
| `positionText` | Posição como texto. |
| `driverNumber` | Número do carro do piloto. |
| `driverId` | Identificador do piloto (chave para drivers_2026). |
| `constructorId` | Identificador da equipe (chave para constructors_2026). |
| `engineManufacturerId` | Identificador do fabricante do motor. |
| `tyreManufacturerId` | Identificador do fabricante dos pneus. |
| `sharedCar` | Se o carro foi compartilhado por dois pilotos (true/false). |
| `laps` | Voltas completadas. |
| `time` | Tempo total da sprint. |
| `timeMillis` | Tempo total em milissegundos. |
| `timePenalty` | Penalidade de tempo aplicada. |
| `timePenaltyMillis` | Penalidade de tempo em milissegundos. |
| `gap` | Diferença para o vencedor. |
| `gapMillis` | Diferença para o vencedor em milissegundos. |
| `gapLaps` | Diferença em voltas. |
| `interval` | Diferença para o carro à frente. |
| `intervalMillis` | Diferença para o carro à frente em milissegundos. |
| `reasonRetired` | Motivo do abandono, quando houver. |
| `points` | Pontos marcados na sprint. |
| `polePosition` | Se largou da pole da sprint (true/false). |
| `qualificationPositionNumber` | Posição numérica no sprint qualifying. |
| `qualificationPositionText` | Posição no sprint qualifying como texto. |
| `gridPositionNumber` | Posição numérica no grid da sprint. |
| `gridPositionText` | Posição no grid da sprint como texto. |
| `positionsGained` | Posições ganhas em relação ao grid. |
| `pitStops` | Número de pit stops. |
| `fastestLap` | Se fez a volta mais rápida da sprint (true/false). |
| `driverOfTheDay` | Se foi eleito Piloto do Dia (true/false). |
| `grandSlam` | Se fez pole + vitória + volta mais rápida + liderou todas as voltas. |

## sprint_qualifying_results_2026

Resultado do sprint qualifying: uma linha por piloto por sprint (128 linhas).

| Coluna | Descrição |
|---|---|
| `raceId` | Identificador da corrida (chave para races_2026). |
| `year` | Ano da temporada (2026). |
| `round` | Número da etapa (2, 4, 5, 9, 12 ou 17). |
| `positionDisplayOrder` | Ordem de exibição da posição. |
| `positionNumber` | Posição numérica. |
| `positionText` | Posição como texto. |
| `driverNumber` | Número do carro do piloto. |
| `driverId` | Identificador do piloto (chave para drivers_2026). |
| `constructorId` | Identificador da equipe (chave para constructors_2026). |
| `engineManufacturerId` | Identificador do fabricante do motor. |
| `tyreManufacturerId` | Identificador do fabricante dos pneus. |
| `time` | Melhor tempo do sprint qualifying. |
| `timeMillis` | Melhor tempo em milissegundos. |
| `q1` | Tempo no SQ1. |
| `q1Millis` | Tempo no SQ1 em milissegundos. |
| `q2` | Tempo no SQ2. |
| `q2Millis` | Tempo no SQ2 em milissegundos. |
| `q3` | Tempo no SQ3. |
| `q3Millis` | Tempo no SQ3 em milissegundos. |
| `gap` | Diferença para a pole. |
| `gapMillis` | Diferença para a pole em milissegundos. |
| `interval` | Diferença para o piloto à frente. |
| `intervalMillis` | Diferença para o piloto à frente em milissegundos. |
| `laps` | Voltas completadas no sprint qualifying. |

## driver_standings_by_round_2026

Classificação de pilotos após cada etapa: uma linha por piloto por etapa (526 linhas).

| Coluna | Descrição |
|---|---|
| `raceId` | Identificador da corrida (chave para races_2026). |
| `year` | Ano da temporada (2026). |
| `round` | Número da etapa (1 a 23). |
| `positionDisplayOrder` | Ordem de exibição da posição. |
| `positionNumber` | Posição no campeonato após a etapa. |
| `positionText` | Posição como texto. |
| `driverId` | Identificador do piloto (chave para drivers_2026). |
| `points` | Pontos acumulados no campeonato após a etapa. |
| `positionsGained` | Posições ganhas no campeonato em relação à etapa anterior. |
| `championshipWon` | Se o piloto garantiu o título nesta etapa (true/false). |

## driver_standings_final_2026

Classificação final de pilotos de 2026 (25 pilotos). Campeão: Kimi Antonelli, 442 pontos.

| Coluna | Descrição |
|---|---|
| `year` | Ano da temporada (2026). |
| `positionDisplayOrder` | Ordem de exibição da posição. |
| `positionNumber` | Posição final no campeonato. |
| `positionText` | Posição como texto. |
| `driverId` | Identificador do piloto (chave para drivers_2026). |
| `points` | Pontos totais no campeonato. |
| `championshipWon` | Se foi o campeão da temporada (true/false). |

## constructor_standings_by_round_2026

Classificação de equipes após cada etapa: uma linha por equipe por etapa (253 linhas).

| Coluna | Descrição |
|---|---|
| `raceId` | Identificador da corrida (chave para races_2026). |
| `year` | Ano da temporada (2026). |
| `round` | Número da etapa (1 a 23). |
| `positionDisplayOrder` | Ordem de exibição da posição. |
| `positionNumber` | Posição no campeonato após a etapa. |
| `positionText` | Posição como texto. |
| `constructorId` | Identificador da equipe (chave para constructors_2026). |
| `engineManufacturerId` | Identificador do fabricante do motor. |
| `points` | Pontos acumulados no campeonato após a etapa. |
| `positionsGained` | Posições ganhas no campeonato em relação à etapa anterior. |
| `championshipWon` | Se a equipe garantiu o título nesta etapa (true/false). |

## constructor_standings_final_2026

Classificação final de equipes de 2026 (11 equipes). Campeã: Mercedes, 736 pontos.

| Coluna | Descrição |
|---|---|
| `year` | Ano da temporada (2026). |
| `positionDisplayOrder` | Ordem de exibição da posição. |
| `positionNumber` | Posição final no campeonato. |
| `positionText` | Posição como texto. |
| `constructorId` | Identificador da equipe (chave para constructors_2026). |
| `engineManufacturerId` | Identificador do fabricante do motor. |
| `points` | Pontos totais no campeonato. |
| `championshipWon` | Se foi a equipe campeã da temporada (true/false). |

## drivers_2026

Pilotos que disputaram a temporada 2026 (25 pilotos). Totais são da carreira inteira, não só de 2026.

| Coluna | Descrição |
|---|---|
| `id` | Identificador do piloto (chave primária). |
| `name` | Nome usado como identificador (ex.: kimi-antonelli). |
| `firstName` | Primeiro nome. |
| `lastName` | Sobrenome. |
| `fullName` | Nome completo. |
| `abbreviation` | Sigla de 3 letras (ex.: ANT). |
| `permanentNumber` | Número permanente do piloto. |
| `dateOfBirth` | Data de nascimento. |
| `placeOfBirth` | Local de nascimento. |
| `nationality` | Nacionalidade (nome do país). |
| `bestChampionshipPosition` | Melhor posição final em um campeonato (carreira). |
| `totalRaceEntries` | Total de GPs inscritos (carreira). |
| `totalRaceStarts` | Total de largadas (carreira). |
| `totalRaceWins` | Total de vitórias (carreira). |
| `totalPodiums` | Total de pódios (carreira). |
| `totalPolePositions` | Total de pole positions (carreira). |
| `totalFastestLaps` | Total de voltas mais rápidas (carreira). |
| `totalPoints` | Total de pontos (carreira). |

## constructors_2026

Equipes que disputaram a temporada 2026 (11 equipes). Totais são da história da equipe, não só de 2026.

| Coluna | Descrição |
|---|---|
| `id` | Identificador da equipe (chave primária). |
| `name` | Nome usado como identificador (ex.: mercedes). |
| `fullName` | Nome completo da equipe. |
| `country` | País de origem da equipe. |
| `bestChampionshipPosition` | Melhor posição final em um campeonato (história). |
| `totalChampionshipWins` | Total de títulos de construtores (história). |
| `totalRaceEntries` | Total de GPs inscritos (história). |
| `totalRaceStarts` | Total de largadas (história). |
| `totalRaceWins` | Total de vitórias (história). |
| `totalPodiums` | Total de pódios (história). |
| `totalPolePositions` | Total de pole positions (história). |
| `totalFastestLaps` | Total de voltas mais rápidas (história). |
| `totalPoints` | Total de pontos (história). |

## circuits_2026

Circuitos da temporada 2026 (23 circuitos, um por etapa).

| Coluna | Descrição |
|---|---|
| `id` | Identificador do circuito (chave primária). |
| `name` | Nome usado como identificador (ex.: interlagos). |
| `fullName` | Nome completo do circuito. |
| `type` | Tipo de circuito (ex.: permanente, de rua). |
| `direction` | Sentido do traçado (horário / anti-horário). |
| `placeName` | Cidade/região onde fica o circuito. |
| `country` | País do circuito. |
| `latitude` | Latitude. |
| `longitude` | Longitude. |
| `length` | Comprimento de uma volta, em km. |
| `turns` | Número de curvas. |
| `totalRacesHeld` | Total de GPs já disputados no circuito (história). |

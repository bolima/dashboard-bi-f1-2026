# Guia — Como montar o dashboard F1 2026 no Power BI Desktop

Guia passo a passo para transformar os dados deste repositório em um dashboard
no **Power BI Desktop** (Windows). Escrito para quem está aprendendo Power BI:
cada passo diz onde clicar e o que esperar.

Tempo estimado: 1 a 2 horas para as 3 páginas.

## O que você precisa

- **Power BI Desktop** instalado (gratuito, baixe na Microsoft Store ou em
  [powerbi.microsoft.com](https://powerbi.microsoft.com/pt-br/desktop/)).
- O arquivo **`f1_2026_powerbi.xlsx`** deste repositório
  (gere com `python scripts/build_data.py` — ver o README).
- As tabelas já vêm limpas e só com a temporada 2026 (etapas 1–23).
  Os nomes das colunas estão em inglês, como no F1DB; o significado de cada
  coluna está em `data/dicionario_dados.md`.

---

## Passo 1 — Importar o Excel

1. Abra o Power BI Desktop e clique em **Obter Dados → Excel**.
2. Selecione o arquivo `f1_2026_powerbi.xlsx`.
3. Na janela **Navegador**, marque estas 12 tabelas:
   `races_2026`, `race_results_2026`, `qualifying_results_2026`,
   `sprint_race_results_2026`, `sprint_qualifying_results_2026`,
   `driver_standings_round_2026`, `driver_standings_final_2026`,
   `constr_standings_round_2026`, `constr_standings_final_2026`,
   `drivers_2026`, `constructors_2026`, `circuits_2026`.
   **Não** marque a aba `Dicionario` — ela é só referência.
4. Clique em **Carregar** e aguarde. São pouco mais de 2.500 linhas no total,
   carrega em segundos.

> Dica: se preferir, dá para importar os CSVs de `data/` um por um
> (**Obter Dados → Texto/CSV**). O resultado é o mesmo; o Excel só é mais rápido.

## Passo 2 — Conferir os tipos de dados

Antes de criar qualquer visual, confira se o Power BI entendeu os tipos certos.
Clique em cada tabela na **Exibição de Dados** e olhe o ícone ao lado do nome
da coluna:

| Coluna | Tipo esperado |
|---|---|
| `points`, `timeMillis`, `q1Millis` etc. | Número decimal |
| `positionNumber`, `round`, `laps`, `pitStops` | Número decimal (o F1DB grava `1.0`, é normal — não é erro) |
| `date`, `sprintRaceDate` | Data |
| `polePosition`, `fastestLap`, `championshipWon` | Verdadeiro/Falso |
| `driverId`, `constructorId`, `raceId`, `circuitId` | Texto |

Se algum tipo estiver errado, selecione a coluna e corrija em
**Ferramentas de Coluna → Tipo de dados**.

## Passo 3 — Relacionamentos (o modelo)

Vá em **Exibição de Modelo** (ícone de diagrama na barra lateral esquerda).
O Power BI costuma criar quase todos os relacionamentos sozinho, porque os
nomes das colunas são iguais. Confira se existem os relacionamentos abaixo
(1 para muitos, filtro em direção única). Se faltar algum, arraste a coluna
de uma tabela até a outra para criar.

**Centro do modelo: `races_2026`**

| De (lado 1) | Para (lado muitos) |
|---|---|
| `races_2026[raceId]` | `race_results_2026[raceId]` |
| `races_2026[raceId]` | `qualifying_results_2026[raceId]` |
| `races_2026[raceId]` | `sprint_race_results_2026[raceId]` |
| `races_2026[raceId]` | `sprint_qualifying_results_2026[raceId]` |
| `races_2026[raceId]` | `driver_standings_round_2026[raceId]` |
| `races_2026[raceId]` | `constr_standings_round_2026[raceId]` |
| `races_2026[circuitId]` | `circuits_2026[id]` |

**Pilotos e equipes**

| De (lado 1) | Para (lado muitos) |
|---|---|
| `drivers_2026[id]` | `race_results_2026[driverId]` |
| `drivers_2026[id]` | `qualifying_results_2026[driverId]` |
| `drivers_2026[id]` | `sprint_race_results_2026[driverId]` |
| `drivers_2026[id]` | `sprint_qualifying_results_2026[driverId]` |
| `drivers_2026[id]` | `driver_standings_round_2026[driverId]` |
| `drivers_2026[id]` | `driver_standings_final_2026[driverId]` |
| `constructors_2026[id]` | `race_results_2026[constructorId]` |
| `constructors_2026[id]` | `qualifying_results_2026[constructorId]` |
| `constructors_2026[id]` | `sprint_race_results_2026[constructorId]` |
| `constructors_2026[id]` | `sprint_qualifying_results_2026[constructorId]` |
| `constructors_2026[id]` | `constr_standings_round_2026[constructorId]` |
| `constructors_2026[id]` | `constr_standings_final_2026[constructorId]` |

**Atenção a 2 armadilhas comuns:**

1. O Power BI às vezes cria um relacionamento errado ligando `round` com
   `round` (etapa com etapa). Se existir, **exclua** — a ligação certa é
   sempre por `raceId`, `driverId` ou `constructorId`.
2. As tabelas `*_final_2026` não têm `raceId` — elas só se ligam a
   `drivers_2026` / `constructors_2026`. É assim mesmo.

## Passo 4 — Medidas DAX

Medidas são fórmulas que você cria uma vez e reutiliza em todos os visuais.
Para criar: clique com o botão direito na tabela `race_results_2026` no painel
**Dados** → **Nova medida**. Cole a fórmula e aperte Enter. Repita para cada
medida abaixo (crie todas na tabela `race_results_2026`, exceto onde indicado).

```dax
Pontos Corridas =
SUM ( race_results_2026[points] )
```

```dax
Pontos Sprint =
SUM ( sprint_race_results_2026[points] )
```

```dax
Pontos Temporada =
[Pontos Corridas] + [Pontos Sprint]
```

> Por que somar as duas? O total do campeonato é corrida + sprint.
> Se somar só `race_results_2026`, o total do Antonelli dá 400 e pouco —
> os 442 pontos oficiais incluem as sprints. Confira na tabela
> `driver_standings_final_2026` se bater.

```dax
Vitórias =
COUNTROWS (
    FILTER ( race_results_2026, race_results_2026[positionNumber] = 1 )
)
```

```dax
Poles =
COUNTROWS (
    FILTER ( qualifying_results_2026, qualifying_results_2026[positionNumber] = 1 )
)
```

```dax
Voltas Mais Rápidas =
COUNTROWS (
    FILTER ( race_results_2026, race_results_2026[fastestLap] = TRUE() )
)
```

```dax
Pódios =
COUNTROWS (
    FILTER ( race_results_2026, race_results_2026[positionNumber] <= 3 )
)
```

```dax
Posição Média =
AVERAGE ( race_results_2026[positionNumber] )
```

```dax
Pontos na Etapa =
SUM ( race_results_2026[points] ) + SUM ( sprint_race_results_2026[points] )
```

```dax
Etapas =
COUNTROWS ( races_2026 )
```

```dax
Pilotos =
COUNTROWS ( drivers_2026 )
```

```dax
Equipes =
COUNTROWS ( constructors_2026 )
```

> **Opcional (nível avançado):** a evolução de pontos por etapa já vem pronta
> na coluna `points` de `driver_standings_by_round_2026` (é o acumulado
> oficial). Se quiser calcular o acumulado você mesmo, a fórmula é:
>
> ```dax
> Pontos Acumulados =
> CALCULATE (
>     [Pontos na Etapa],
>     FILTER ( ALL ( races_2026 ), races_2026[round] <= MAX ( races_2026[round] ) )
> )
> ```

---

## Página 1 — Visão geral da temporada

Objetivo: responder "quem ganhou o quê em 2026?" em um olhar.

1. **Cartões (visual Cartão)** no topo, 4 lado a lado:
   - `Etapas` (deve mostrar 23)
   - `Pilotos` (25)
   - `Equipes` (11)
   - `Pontos Temporada` com filtro de piloto = Antonelli (442) — ou deixe sem
     filtro e mostre o total de pontos distribuídos na temporada.
2. **Tabela** — classificação final de pilotos:
   - Colunas: `drivers_2026[fullName]`, `driver_standings_final_2026[positionNumber]`,
     `driver_standings_final_2026[points]`.
   - Ordene por `positionNumber` crescente. O topo deve ser Antonelli — 442.
3. **Gráfico de barras** — pontos por equipe:
   - Eixo Y: `constructors_2026[fullName]`; Eixo X: `constr_standings_final_2026[points]`.
   - Ordene do maior para o menor. Mercedes (736) fica no topo.
4. **Gráfico de colunas** — vitórias por piloto:
   - Eixo X: `drivers_2026[fullName]`; Eixo Y: medida `Vitórias`.
   - Use o filtro do visual para mostrar só o Top 10.
5. **Gráfico de rosca (donut)** — poles por piloto:
   - Legenda: `drivers_2026[fullName]`; Valores: medida `Poles`.

## Página 2 — Evolução por etapa

Objetivo: mostrar como o campeonato foi se desenhando corrida a corrida.

1. **Gráfico de linhas** — evolução dos pontos (o visual principal da página):
   - Eixo X: `driver_standings_round_2026[round]`
   - Eixo Y: `driver_standings_round_2026[points]` (já é o acumulado oficial)
   - Legenda: `drivers_2026[fullName]`
   - **Importante:** com 25 pilotos o gráfico vira espaguete. No painel de
     filtros do visual, use **Top N = 5** por `Pontos Temporada` para mostrar
     só os 5 primeiros do campeonato.
2. **Gráfico de colunas empilhadas** — pontos por etapa:
   - Eixo X: `races_2026[round]`; Eixo Y: medida `Pontos na Etapa`;
     Legenda: `constructors_2026[fullName]`.
3. **Matriz** — pontos acumulados por piloto e etapa:
   - Linhas: `drivers_2026[fullName]`; Colunas: `driver_standings_round_2026[round]`;
     Valores: `driver_standings_round_2026[points]`.
   - Filtre os 5 primeiros para a matriz não ficar gigante.
4. **Segmentação de dados (slicer)** — `drivers_2026[fullName]`, para o leitor
   filtrar a página por um piloto e ver só a linha dele.

## Página 3 — Comparação de pilotos

Objetivo: colocar dois (ou mais) pilotos lado a lado.

1. **Segmentação de dados** — `drivers_2026[fullName]` com seleção múltipla.
   Escolha 2 pilotos (ex.: Antonelli x Verstappen) — todos os visuais da
   página passam a mostrar só eles.
2. **Tabela comparativa** — uma linha por piloto:
   - Colunas: `fullName`, `Pontos Temporada`, `Vitórias`, `Poles`, `Pódios`,
     `Voltas Mais Rápidas`, `Posição Média`.
3. **Gráfico de linhas** — pontos acumulados por etapa:
   - Igual ao da Página 2, mas a legenda é só dos pilotos selecionados na
     segmentação. Dá para ver em que etapa um passou o outro.
4. **Gráfico de barras clusterizado** — vitórias, poles e pódios:
   - Eixo Y: `fullName`; Valores: `Vitórias`, `Poles`, `Pódios`.
5. **Matriz confronto direto** — quem terminou na frente em cada corrida:
   - Linhas: `races_2026[officialName]`; Colunas: `drivers_2026[fullName]`;
     Valores: `race_results_2026[positionNumber]` (use "Mínimo" como agregação).
   - O menor número da linha é quem chegou na frente naquela etapa.

> **Ideia extra:** compare companheiros de equipe — selecione os 2 pilotos da
> mesma equipe na segmentação e veja quem venceu o duelo interno na temporada.

---

## Finalização

- **Salvar:** `Arquivo → Salvar como` → `dashboard-f1-2026.pbix`. O `.pbix`
  guarda os dados e os visuais — é o arquivo que você abre no Power BI Desktop.
- **Publicar (opcional):** `Publicar` no Power BI Desktop envia o relatório
  para o serviço do Power BI (precisa de conta Microsoft). Dá para embutir o
  link no README do GitHub e no post do LinkedIn.
- **Atualizar os dados:** rode `python scripts/build_data.py` de novo (se sair
  uma versão nova do F1DB), substitua o `.xlsx` e clique em **Atualizar** no
  Power BI Desktop. Os visuais recalculam sozinhos.

## Problemas comuns

| Sintoma | Causa provável | Correção |
|---|---|---|
| Visual mostra valores em branco | Relacionamento faltando ou errado | Confira a Exibição de Modelo (Passo 3) |
| Total de pontos do campeão não bate 442 | Somou só as corridas, sem as sprints | Use a medida `Pontos Temporada` (corridas + sprint) |
| `positionNumber` aparece como 1,0 / 2,0 | É decimal no F1DB, está certo | Se preferir inteiro, mude o tipo para Número inteiro |
| Tempos aparecem como números gigantes | `timeMillis` está em milissegundos | Divida por 1000 para ter segundos, ou formate como duração |
| O Power BI criou uma hierarquia de data automática | `races_2026[date]` virou hierarquia | Desative em **Arquivo → Opções → Carregamento de dados → desmarcar "Data/hora automática"**, ou ignore a hierarquia e use `round` no eixo X |
| A linha do gráfico de evolução está "serrilhada" | O eixo X está ordenando `round` como texto | Confira se `round` é número (Passo 2) |

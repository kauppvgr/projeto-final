**Aluna:** Vitoria Kaupp **Turma:** Visualização de Dados e Business Inteligence T4

## Objetivo:

Analisar cargos, departamentos, salários e distribuição geográfica a partir da base de dados de Recursos Humanos,
utilizando consultas SQL e Análise Exploratória de Dados em Python para apoiar a tomada de decisão e compreender melhor:

1.  A distribuição dos salários
2. Relação entre cargos e departamentos
3. Padrões de remuneração por região

## Base de Dados

| Tabela | Descrição | Fato ou Dimensão |
| :--- | :--- | :--- |
| HR.COUNTRIES | Cadastro dos países e o vínculo com suas respectivas regiões | DIMENSÃO |
| HR.DEPARTMENTS | Cadastro dos departamentos da empresa, e códigos dos gestores | DIMENSÃO |
| HR.EMPLOYEES | Dados cadastrais dos colaboradores, salários, comissões e datas de contratação | FATO |
| HR.JOBS | Catálogo de cargos com título e faixas salariais (mínimo e máximo) | DIMENSÃO |
| HR.JOB_HISTORY| Histórico de cargos anteriores, datas de início e fim e departamentos ocupados pelos colaboradores | FATO |
| HR.LOCATIONS | Endereços físicos dos escritórios | DIMENSÃO |
| HR.REGIONS | Continentes onde a empresa atua | DIMENSÃO |

## Problema a ser resolvido:

A equipe de análise foi chamada para estudar os dados de RH da empresa, com foco em funcionários, cargos, departamentos, salários e distribuição geográfica. O objetivo é entender melhor a distribuição dos salários, a relação entre cargos e departamentos e os padrões de remuneração por região.

## Desafio:

A equipe de RH precisa das seguintes informações:

**Query 1 — Salário por Departamento e Cargo:**
Objetivo: analisar a distribuição de salários por departamento e cargo. 
Relacionamento sugerido: EMPLOYEES com LEFT JOIN em DEPARTMENTS e JOBS.

**Query 2 — Funcionários por Região (com localização)**
Objetivo: analisar salários e distribuição geográfica (Cidade, Estado ou País).
Relacionamento sugerido: EMPLOYEES com LEFT JOIN em DEPARTMENTS, LOCATIONS, COUNTRIES e REGIONS.

## Principais resultados

### Salários, Departamentos e Movimentações (Query 1)

| Medida | Salário (USD) |
|---|---|
| Média | $ 6,461.83 |
| Mediana | $ 6,200.00 |
| Mínimo | $ 2,100.00 |
| Máximo | $ 24,000.00 |
| Desvio padrão | $ 3,909.58 |
| Assimetria | 1.32 |

![Histograma da distribuição dos salários](graficos/histograma_salarios_q1.png)

- O departamento com maior média salarial é **Executive** ($ 19,333.33, com 3 funcionários), enquanto **Shipping** concentra a maior parte da equipe analisada (45 funcionários, com média de $ 3,475.56), seguido por **Sales** (34 funcionários, com média de $ 8,955.88).
- A funcionária **Kimberely Grant** (`employee_id = 178`, *Sales Representative*, $ 7,000.00) é o único registro sem departamento atribuído (`department_id` nulo) e foi mantida na base.
- Os **7 funcionários com movimentação** no histórico (`JOB_HISTORY`) têm salário médio de **$ 11,271.43** (mediana $ 11,000.00), quase o dobro dos **100 sem movimentação** (média de **$ 6,125.16** e mediana $ 6,000.00).

*Fazendo a análise dos dados, levantei a seguinte pergunta: o único registro com `department_id` nulo (Kimberely Grant, `employee_id = 178`, Sales Representative, $ 7,000.00) deve ser descartado da base?*
*A conclusão é que **não deve ser removido**: o salário de $ 7,000.00 é totalmente coerente com o cargo de Sales Representative e apenas a vinculação ao departamento está ausente. Por isso, o registro foi mantido nas análises gerais de salário e excluído naturalmente apenas nos agrupamentos por departamento.*
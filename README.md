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


    
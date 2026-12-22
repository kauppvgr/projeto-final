from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


pasta = Path (__file__).parent
pasta_graficos = pasta / "graficos"
pasta_graficos.mkdir(exist_ok=True)


def mostrar_grafico(nome_arquivo):
  plt.tight_layout()
  plt.savefig(pasta_graficos / nome_arquivo, dpi=150)
  plt.show()
  plt.close()

for arquivo in ["query_01.csv", "query_02.csv" ]:
    if not (pasta / arquivo).exists():
        raise FileNotFoundError(f"Salve {arquivo} na pasta {pasta}")

# Configuração visual dos gráficos
sns.set_theme(style="whitegrid")

# ANÁLISE 1: SALÁRIOS POR DEPARTAMENTO, CARGO E HISTÓRICO (query_01.csv)

df_q1 = pd.read_csv(pasta / "query_01.csv")
df_q1.columns = df_q1.columns.str.strip().str.lower()

print("=" * 60)
print("ANÁLISE 1 - QUERY 01 (Departamentos, Cargos e Movimentações)")
print("=" * 60)
print(f"Dimensões: {df_q1.shape[0]} linhas x {df_q1.shape[1]} colunas")
print(f"Funcionários únicos (employee_id): {df_q1['employee_id'].nunique()}")
print(f"Linhas duplicadas: {df_q1.duplicated().sum()}")
print("\nValores nulos por coluna:")
print(df_q1.isnull().sum())
print("\n- Funcionário sem departamento -")
print(df_q1[df_q1["department_id"].isnull()][["employee_id", "first_name", "last_name", "job_title", "salary"]])

# Estatísticas básicas 
salario = df_q1["salary"]

print("\n- Estatísticas Gerais de Salário -")
print(f"Média:             $ {salario.mean():,.2f}")
print(f"Mediana:           $ {salario.median():,.2f}")
print(f"Desvio Padrão:     $ {salario.std():,.2f}")
print(f"Mínimo:            $ {salario.min():,.2f}")
print(f"Máximo:            $ {salario.max():,.2f}")
print(f"Assimetria:        {salario.skew():.2f}")

# Detecção de Outliers (Regra do IQR)
q1, q3 = salario.quantile([0.25, 0.75])
iqr = q3 - q1
limite_inferior = q1 - 1.5 * iqr
limite_superior = q3 + 1.5 * iqr

outliers = df_q1[(salario < limite_inferior) | (salario > limite_superior)]

print("\n- Detecção de Outliers (Regra do IQR) -")
print(f"Q1 (25%): $ {q1:,.2f} | Q3 (75%): $ {q3:,.2f} | IQR: $ {iqr:,.2f}")
print(f"Limite inferior: $ {limite_inferior:,.2f} | Limite superior: $ {limite_superior:,.2f}")
print(f"Quantidade de outliers encontrados: {len(outliers)}")
print(
    outliers[[
        "employee_id",
        "first_name",
        "last_name",
        "job_title",
        "department_name",
        "salary",
    ]]
)

# Agrupamento por Departamento
print("\n- Salário por Departamento - 5 maiores médias -")
resumo_dept = (
    df_q1.groupby("department_name")["salary"]
    .agg(["count", "mean", "median", "std", "min", "max"])
    .sort_values(by="mean", ascending=False)
    .round(2)
)
print(resumo_dept.head())

print("\n- Salário por Departamento - 5 menores médias -")
print(resumo_dept.tail())

# Agrupamento por Cargo
print("\n- Salário por Cargo - 5 maiores médias -")
resumo_cargo = (
    df_q1.groupby("job_title")["salary"]
    .agg(["count", "mean", "median", "std", "min", "max"])
    .sort_values(by="mean", ascending=False)
    .round(2)
)
print(resumo_cargo.head())

print("\n- Salário por Cargo - 5 menores médias -")
print(resumo_cargo.tail())


# Insight extra: impacto das movimentações de cargo no salário (coluna originada da tabela JOB_HISTORY)
if "qtd_movimentacoes" in df_q1.columns:
    print("\n- Salário vs. Histórico de Movimentações -")
    df_q1["teve_movimentacao"] = df_q1["qtd_movimentacoes"].apply(
        lambda x: "Com movimentação (>0)" if x > 0 else "Sem movimentação (0)"
    )
    print(
        df_q1.groupby("teve_movimentacao")["salary"]
        .agg(["count", "mean", "median"])
        .round(2)
    )

# Gráfico 1: Histograma da distribuição salarial
plt.figure(figsize=(10, 5))
sns.histplot(df_q1["salary"], bins=15, kde=True, color="#2b5c8f")
plt.axvline(salario.mean(), color="red", linestyle="--", label=f"Média: ${salario.mean():,.0f}")
plt.axvline(salario.median(), color="green", linestyle="--", label=f"Mediana: ${salario.median():,.0f}")
plt.title("Distribuição dos Salários - Visão Geral (Query 1)")
plt.xlabel("Salário (USD)")
plt.ylabel("Quantidade de Funcionários")
plt.legend()
mostrar_grafico("histograma_salarios_q1.png")
import pandas as pd

df = pd.read_csv("Base_Vendas_2026.csv", encoding="latin1")

print(df.head())

print(df.info())

print(df.isnull().sum())

df = df.drop_duplicates()

df["Data"] = pd.to_datetime(df["Data"], dayfirst=True, errors="coerce")

df["Ano"] = df["Data"].dt.year
df["Mes"] = df["Data"].dt.month_name()
df["Dia"] = df["Data"].dt.day
df["Trimestre"] = df["Data"].dt.quarter

df.to_excel("Base_Vendas_Limpa.xlsx", index=False)

print("\nBase limpa criada com sucesso!")
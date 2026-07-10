import pandas as pd

df = pd.read_csv(
    "Base_Vendas_2026.csv",
    sep=";",
    encoding="latin1"
)

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.normalize("NFKD")
    .str.encode("ascii", errors="ignore")
    .str.decode("utf-8")
)

df["data"] = pd.to_datetime(df["data"], dayfirst=True)


numericas = [
    "custo",
    "lucro",
    "quantidade",
    "valor_unitario",
    "desconto",
    "valor_total"
]

for coluna in numericas:
    df[coluna] = pd.to_numeric(df[coluna])


df = df.drop_duplicates()


print(df.isnull().sum())


df.to_csv("Base_Vendas_Limpa.csv", index=False)

print("\nBase limpa criada com sucesso.")

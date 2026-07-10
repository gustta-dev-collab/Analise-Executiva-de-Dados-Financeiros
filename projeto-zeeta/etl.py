import pandas as pd

print("=" * 60)
print("ANÁLISE DE VENDAS - GL MOTORS")
print("=" * 60)


df = pd.read_csv(
    "Base_Vendas_2026.csv",
    sep=";",
    encoding="latin1"
)

print("\nBase carregada com sucesso!")


print("\nQuantidade de registros:", len(df))

print("\nColunas:")

print(df.columns)


for coluna in df.select_dtypes(include="object"):

    df[coluna] = df[coluna].str.strip()



duplicados = df.duplicated().sum()

print("\nDuplicados:", duplicados)

df = df.drop_duplicates()



df["Data"] = pd.to_datetime(
    df["Data"],
    dayfirst=True,
    errors="coerce"
)


df["Ano"] = df["Data"].dt.year

df["Mes"] = df["Data"].dt.month

df["Nome Mes"] = df["Data"].dt.month_name()

df["Dia"] = df["Data"].dt.day

df["Semana"] = df["Data"].dt.isocalendar().week



df["Valor Unitário"] = (

    df["Valor Unitário"]

    .astype(str)

    .str.replace("R$", "", regex=False)

    .str.replace(".", "", regex=False)

    .str.replace(",", ".", regex=False)

)

df["Valor Unitário"] = pd.to_numeric(df["Valor Unitário"])

df["Valor Total"] = (

    df["Valor Total"]

    .astype(str)

    .str.replace("R$", "", regex=False)

    .str.replace(".", "", regex=False)

    .str.replace(",", ".", regex=False)

)

df["Valor Total"] = pd.to_numeric(df["Valor Total"])



receita = df["Valor Total"].sum()

print(f"\nReceita Total: R$ {receita:,.2f}")



ticket = df["Valor Total"].mean()

print(f"Ticket Médio: R$ {ticket:,.2f}")



print("\nTOP PRODUTOS")

print(

    df.groupby("Produto")["Valor Total"]

    .sum()

    .sort_values(ascending=False)

)


print("\nTOP VENDEDORES")

print(

    df.groupby("Vendedor")["Valor Total"]

    .sum()

    .sort_values(ascending=False)

)



df.to_excel("Base_Vendas_Tratada.xlsx", index=False)

print("\nArquivo exportado!")
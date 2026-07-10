import pandas as pd


df = pd.read_excel("Base_Vendas_Tratada.xlsx")

print("=" * 60)
print("ANÁLISE EXPLORATÓRIA")
print("=" * 60)


receita = df["Valor Total"].sum()
print(f"\nReceita Total: R$ {receita:,.2f}")

ticket = df["Valor Total"].mean()
print(f"Ticket Médio: R$ {ticket:,.2f}")


print(f"\nQuantidade de vendas: {len(df)}")


print("\nTOP 10 Produtos")

print(
    df.groupby("Produto")["Valor Total"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)


print("\nTOP Vendedores")

print(
    df.groupby("Vendedor")["Valor Total"]
    .sum()
    .sort_values(ascending=False)
)


print("\nReceita por Estado")

print(
    df.groupby("Estado")["Valor Total"]
    .sum()
    .sort_values(ascending=False)
)


print("\nForma de Pagamento")

print(
    df["Forma de Pagamento"]
    .value_counts()
)


print("\nTOP Clientes")

print(
    df.groupby("Cliente")["Valor Total"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

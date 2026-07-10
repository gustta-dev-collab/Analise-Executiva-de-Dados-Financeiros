import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus


USUARIO = "postgres"
SENHA = quote_plus("Gustavo@12")
HOST = "localhost"
PORTA = "5432"
BANCO = "projeto_analise_vendas"

engine = create_engine(
    f"postgresql+psycopg2://{USUARIO}:{SENHA}@{HOST}:{PORTA}/{BANCO}"
)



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
    .str.replace("á", "a")
    .str.replace("à", "a")
    .str.replace("ã", "a")
    .str.replace("â", "a")
    .str.replace("é", "e")
    .str.replace("ê", "e")
    .str.replace("í", "i")
    .str.replace("ó", "o")
    .str.replace("ô", "o")
    .str.replace("õ", "o")
    .str.replace("ú", "u")
    .str.replace("ç", "c")
    .str.replace("º", "")
    .str.replace("ª", "")
)

print("Colunas:")
print(df.columns)


df["data"] = pd.to_datetime(
    df["data"],
    dayfirst=True,
    errors="coerce"
)



df["desconto"] = (
    df["desconto"]
    .astype(str)
    .str.replace("%", "", regex=False)
)



df.to_sql(
    "vendas",
    engine,
    if_exists="append",
    index=False
)

print("Dados importados com sucesso!")
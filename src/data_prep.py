from pathlib import Path
import pandas as pd

DATA_PATH = Path("dados/sales.csv")


def load_sales_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Carrega e normaliza os dados de vendas a partir do CSV."""
    df = pd.read_csv(path)
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    df["quantidade"] = pd.to_numeric(df["quantidade"], errors="coerce").fillna(0)
    df["preco_unitario"] = pd.to_numeric(df["preco_unitario"], errors="coerce").fillna(0.0)
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    df["mes"] = df["data"].dt.to_period("M").astype(str)
    return df.dropna(subset=["data"]).reset_index(drop=True)

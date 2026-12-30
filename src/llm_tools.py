from src.data_prep import load_sales_data
from src.metrics import compute_kpis, revenue_by_category, revenue_by_month


def get_sales_summary() -> dict:
    """Ferramenta de leitura: devolve KPIs gerais calculados em Python."""
    df = load_sales_data()
    return compute_kpis(df)


def get_category_breakdown() -> list[dict]:
    """Ferramenta de leitura: devolve receita e unidades por categoria."""
    df = load_sales_data()
    return revenue_by_category(df).to_dict(orient="records")


def get_monthly_trend() -> list[dict]:
    """Ferramenta de leitura: devolve evolução mensal de receita."""
    df = load_sales_data()
    return revenue_by_month(df).to_dict(orient="records")

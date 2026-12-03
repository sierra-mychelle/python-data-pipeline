import pandas as pd

def add_total(df: pd.DataFrame, price_col: str, qty_col: str) -> pd.DataFrame:
    """Add a 'total' column = price * quantity."""
    df = df.copy()
    df["total"] = df[price_col] * df[qty_col]
    return df
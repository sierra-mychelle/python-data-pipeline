import pandas as pd

def check_no_nulls(df: pd.DataFrame, columns: list) -> list:
    """Return a list of columns that contain null values."""
    return [col for col in columns if df[col].isnull().any()]

def check_positive(df: pd.DataFrame, column: str) -> bool:
    """Return True if all values in the column are positive."""
    return (df[column] > 0).all()
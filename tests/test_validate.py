import pandas as pd
from pipeline.validate import check_no_nulls, check_positive

def test_check_no_nulls_flags_missing():
    df = pd.DataFrame({"a": [1, None], "b": [1, 2]})
    assert check_no_nulls(df, ["a", "b"]) == ["a"]

def test_check_positive_true():
    df = pd.DataFrame({"price": [10, 20]})
    assert bool(check_positive(df, "price")) is True

def test_check_positive_false():
    df = pd.DataFrame({"price": [10, -5]})
    assert bool(check_positive(df, "price")) is False

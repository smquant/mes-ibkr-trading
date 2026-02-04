from ib_insync import util
import pandas as pd
from pathlib import Path


def bars_to_df(bars) -> pd.DataFrame:
    df = util.df(bars)
    if df.empty:
        return df
    df["date"] = pd.to_datetime(df["date"])
    return df.set_index("date")


def save_csv(df: pd.DataFrame, path: str) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(p)

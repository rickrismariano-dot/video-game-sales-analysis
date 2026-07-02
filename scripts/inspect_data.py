"""Quick one-off inspection of the raw Kaggle data to guide the notebook."""
import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).parent.parent / "data" / "vgsales.csv")
print("Shape:", df.shape)
print("\nDtypes:\n", df.dtypes)
print("\nMissing values per column:\n", df.isnull().sum())
print("\nYear range:", df["Year"].min(), "-", df["Year"].max())
print("Duplicate rows:", df.duplicated().sum())
print("\nUnique platforms:", df["Platform"].nunique())
print("Unique genres:", df["Genre"].nunique())
print("Unique publishers:", df["Publisher"].nunique())
print("\nGlobal sales total (millions):", round(df["Global_Sales"].sum(), 1))

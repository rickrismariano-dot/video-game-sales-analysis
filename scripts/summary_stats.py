"""Prints the headline numbers used in the README."""
import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).parent.parent / "data" / "vgsales.csv")
df["Publisher"] = df["Publisher"].fillna("Unknown")

region_cols = ["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"]
gr = df.groupby("Genre")[region_cols].sum()
gr_pct = gr / gr.sum() * 100
gr_pct.columns = ["NA", "EU", "JP", "Other"]

best = df.loc[df["Global_Sales"].idxmax()]
plat = df.groupby("Platform")["Global_Sales"].sum().sort_values(ascending=False)
genre = df.groupby("Genre")["Global_Sales"].sum().sort_values(ascending=False)
pub = df.groupby("Publisher")["Global_Sales"].sum().sort_values(ascending=False)

td = df.dropna(subset=["Year"]).copy()
td["Year"] = td["Year"].astype(int)
td = td[(td["Year"] >= 1980) & (td["Year"] <= 2017)]
peak = int(td.groupby("Year")["Global_Sales"].sum().idxmax())

print(f"games={len(df):,}")
print(f"total_sales={df['Global_Sales'].sum():,.1f}")
print(f"best_game={best['Name']} ({best['Global_Sales']:.1f}M, {best['Platform']})")
print(f"top_platform={plat.index[0]} ({plat.iloc[0]:,.0f}M)")
print(f"top_genre={genre.index[0]} ({genre.iloc[0]:,.0f}M)")
print(f"top_publisher={pub.index[0]} ({pub.iloc[0]:,.0f}M)")
print(f"jp_top_genre={gr_pct['JP'].idxmax()} ({gr_pct['JP'].max():.1f}% of JP)")
print(f"na_top_genre={gr_pct['NA'].idxmax()} ({gr_pct['NA'].max():.1f}% of NA)")
print(f"peak_year={peak}")
print(f"na_total={df['NA_Sales'].sum():,.0f}M  eu={df['EU_Sales'].sum():,.0f}M  jp={df['JP_Sales'].sum():,.0f}M")

"""
build_notebook.py
-----------------
Programmatically builds notebooks/game_sales_analysis.ipynb using nbformat.

Building from code keeps the notebook structure valid. After this runs, execute
the notebook to populate outputs and export the chart images:
    jupyter nbconvert --to notebook --execute --inplace notebooks/game_sales_analysis.ipynb
"""

import os
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []


def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))


def code(src):
    cells.append(nbf.v4.new_code_cell(src))


# ---------------------------------------------------------------- Title
md(
    "# 🎮 Video Game Sales Analysis (1980–2020)\n"
    "\n"
    "**Author:** Rickris Mariano  \n"
    "**Goal:** Explore ~16,600 video games to understand what sells, how tastes "
    "differ across regions, and how the industry evolved over four decades.\n"
    "\n"
    "**Data source:** [Video Game Sales](https://www.kaggle.com/datasets/gregorut/videogamesales) "
    "by GregorySmith on Kaggle (scraped from vgchartz.com). All sales figures are "
    "in **millions of units**.\n"
    "\n"
    "This is real-world data — it comes with genuine quality issues (missing "
    "release years and publishers) that we'll clean, just like on the job."
)

# ---------------------------------------------------------------- Setup
md(
    "## 1. Setup & Load the Data\n"
    "\n"
    "Import our tools and load the raw CSV downloaded from Kaggle."
)
code(
    "import pandas as pd\n"
    "import numpy as np\n"
    "import matplotlib.pyplot as plt\n"
    "import seaborn as sns\n"
    "from pathlib import Path\n"
    "\n"
    "sns.set_theme(style='whitegrid', palette='deep')\n"
    "plt.rcParams['figure.figsize'] = (10, 6)\n"
    "plt.rcParams['axes.titlesize'] = 14\n"
    "plt.rcParams['axes.titleweight'] = 'bold'\n"
    "\n"
    "IMAGES = Path('..') / 'images'\n"
    "IMAGES.mkdir(exist_ok=True)\n"
    "\n"
    "df = pd.read_csv(Path('..') / 'data' / 'vgsales.csv')\n"
    "print(f'Loaded {len(df):,} rows and {df.shape[1]} columns')\n"
    "df.head()"
)

# ---------------------------------------------------------------- Inspect
md(
    "## 2. Inspect the Data\n"
    "\n"
    "Understand the columns, types, and quality before analyzing. The sales "
    "columns are regional (`NA`, `EU`, `JP`, `Other`) plus a `Global` total, all "
    "in millions of units."
)
code("df.info()")
code("df.describe()")
code(
    "# Real data quality check\n"
    "print('Missing values per column:')\n"
    "print(df.isnull().sum())\n"
    "print(f'\\nDuplicate rows: {df.duplicated().sum()}')\n"
    "print(f'\\nYear column dtype: {df[\"Year\"].dtype}  (float because missing '\n"
    "      'values force NaN)')"
)

# ---------------------------------------------------------------- Clean
md(
    "## 3. Clean the Data\n"
    "\n"
    "Two real quality problems to fix:\n"
    "\n"
    "1. **271 missing `Year` values.** For time-trend analysis a year is "
    "essential, so we'll keep the full dataset for overall stats but use a "
    "year-filtered copy for time charts. We also cast `Year` to a proper "
    "integer.\n"
    "2. **58 missing `Publisher` values.** We fill these with `'Unknown'` so we "
    "don't silently drop games when ranking publishers.\n"
    "\n"
    "There are also a handful of far-future years (data entry errors); we cap the "
    "time analysis at 2017, after which the dataset is sparse and unreliable."
)
code(
    "clean = df.copy()\n"
    "\n"
    "# Fill missing publishers\n"
    "clean['Publisher'] = clean['Publisher'].fillna('Unknown')\n"
    "\n"
    "# A year-filtered copy for time-series work: drop missing years, cast to int,\n"
    "# and keep only the reliably-populated range (1980-2017).\n"
    "time_df = clean.dropna(subset=['Year']).copy()\n"
    "time_df['Year'] = time_df['Year'].astype(int)\n"
    "time_df = time_df[(time_df['Year'] >= 1980) & (time_df['Year'] <= 2017)]\n"
    "\n"
    "print(f'Full dataset:        {len(clean):,} games')\n"
    "print(f'Time-analysis subset: {len(time_df):,} games (1980-2017, year known)')\n"
    "print(f'Publishers filled:   {(df[\"Publisher\"].isnull()).sum()} -> Unknown')"
)

# ---------------------------------------------------------------- KPIs
md(
    "## 4. Analysis & Visualization\n"
    "\n"
    "### 4.1 Headline KPIs"
)
code(
    "total_games = len(clean)\n"
    "total_sales = clean['Global_Sales'].sum()\n"
    "best_game = clean.loc[clean['Global_Sales'].idxmax()]\n"
    "\n"
    "print(f'Total games:          {total_games:,}')\n"
    "print(f'Total global sales:   {total_sales:,.1f} million units')\n"
    "print(f'Best-selling game:    {best_game[\"Name\"]} '\n"
    "      f'({best_game[\"Global_Sales\"]:.1f}M units, {best_game[\"Platform\"]})')"
)

# ---------------------------------------------------------------- Top platforms
md(
    "### 4.2 Which platforms sold the most?\n"
    "Console generations rise and fall — total sales show the heavyweights."
)
code(
    "plat = (clean.groupby('Platform')['Global_Sales']\n"
    "        .sum().sort_values(ascending=False).head(10))\n"
    "\n"
    "ax = sns.barplot(x=plat.values, y=plat.index, color='#4C72B0')\n"
    "ax.set_title('Top 10 Platforms by Global Sales')\n"
    "ax.set_xlabel('Global Sales (millions of units)')\n"
    "ax.set_ylabel('')\n"
    "for i, v in enumerate(plat.values):\n"
    "    ax.text(v, i, f' {v:,.0f}M', va='center')\n"
    "plt.tight_layout()\n"
    "plt.savefig(IMAGES / 'top_platforms.png', dpi=120, bbox_inches='tight')\n"
    "plt.show()"
)

# ---------------------------------------------------------------- Top genres
md(
    "### 4.3 Which genres are most popular?\n"
    "What kinds of games move the most units overall."
)
code(
    "genre = (clean.groupby('Genre')['Global_Sales']\n"
    "         .sum().sort_values(ascending=False))\n"
    "\n"
    "ax = sns.barplot(x=genre.values, y=genre.index, color='#55A868')\n"
    "ax.set_title('Global Sales by Genre')\n"
    "ax.set_xlabel('Global Sales (millions of units)')\n"
    "ax.set_ylabel('')\n"
    "plt.tight_layout()\n"
    "plt.savefig(IMAGES / 'top_genres.png', dpi=120, bbox_inches='tight')\n"
    "plt.show()"
)

# ---------------------------------------------------------------- Over time
md(
    "### 4.4 How did the industry grow over time?\n"
    "Total units sold per release year reveals the industry's boom and the "
    "dataset's tail-off (a data-coverage artifact, not a real market crash)."
)
code(
    "yearly = time_df.groupby('Year')['Global_Sales'].sum()\n"
    "\n"
    "ax = sns.lineplot(x=yearly.index, y=yearly.values,\n"
    "                  marker='o', linewidth=2.5, color='#C44E52')\n"
    "ax.set_title('Global Video Game Sales by Release Year (1980-2017)')\n"
    "ax.set_xlabel('Release Year')\n"
    "ax.set_ylabel('Global Sales (millions of units)')\n"
    "plt.tight_layout()\n"
    "plt.savefig(IMAGES / 'sales_over_time.png', dpi=120, bbox_inches='tight')\n"
    "plt.show()"
)

# ---------------------------------------------------------------- Regional share
md(
    "### 4.5 How do regions compare in total?\n"
    "North America is the biggest market overall — but the size gap matters for "
    "where a publisher focuses launches."
)
code(
    "regions = {'North America': 'NA_Sales', 'Europe': 'EU_Sales',\n"
    "           'Japan': 'JP_Sales', 'Other': 'Other_Sales'}\n"
    "region_totals = {name: clean[col].sum() for name, col in regions.items()}\n"
    "region_totals = pd.Series(region_totals).sort_values(ascending=False)\n"
    "\n"
    "ax = region_totals.plot.bar(color=sns.color_palette('deep'), rot=0)\n"
    "ax.set_title('Total Sales by Region')\n"
    "ax.set_xlabel(''); ax.set_ylabel('Sales (millions of units)')\n"
    "for i, v in enumerate(region_totals.values):\n"
    "    ax.text(i, v, f'{v:,.0f}M', ha='center', va='bottom')\n"
    "plt.tight_layout()\n"
    "plt.savefig(IMAGES / 'regional_share.png', dpi=120, bbox_inches='tight')\n"
    "plt.show()"
)

# ---------------------------------------------------------------- Regional genre heatmap
md(
    "### 4.6 Do regions have different tastes? (the interesting part)\n"
    "\n"
    "This heatmap shows, **within each region**, what share of sales each genre "
    "makes up. Reading down a column tells you that region's preferences. Watch "
    "Japan's **Role-Playing** love versus North America's & Europe's **Action / "
    "Shooter** lean — a classic real-world insight."
)
code(
    "region_cols = ['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales']\n"
    "genre_region = clean.groupby('Genre')[region_cols].sum()\n"
    "\n"
    "# Convert to % of each region's total (normalize each column)\n"
    "genre_region_pct = genre_region / genre_region.sum() * 100\n"
    "genre_region_pct.columns = ['North America', 'Europe', 'Japan', 'Other']\n"
    "genre_region_pct = genre_region_pct.sort_values('North America', ascending=False)\n"
    "\n"
    "plt.figure(figsize=(9, 8))\n"
    "ax = sns.heatmap(genre_region_pct, annot=True, fmt='.1f', cmap='YlGnBu',\n"
    "                 cbar_kws={'label': '% of region\\'s total sales'})\n"
    "ax.set_title('Genre Preference by Region (% within each region)')\n"
    "ax.set_xlabel(''); ax.set_ylabel('')\n"
    "plt.tight_layout()\n"
    "plt.savefig(IMAGES / 'genre_by_region_heatmap.png', dpi=120, bbox_inches='tight')\n"
    "plt.show()"
)

# ---------------------------------------------------------------- Top publishers
md(
    "### 4.7 Who are the top publishers?\n"
    "The companies that shipped the most units across the whole period."
)
code(
    "pub = (clean.groupby('Publisher')['Global_Sales']\n"
    "       .sum().sort_values(ascending=False).head(10))\n"
    "\n"
    "ax = sns.barplot(x=pub.values, y=pub.index, color='#8172B3')\n"
    "ax.set_title('Top 10 Publishers by Global Sales')\n"
    "ax.set_xlabel('Global Sales (millions of units)')\n"
    "ax.set_ylabel('')\n"
    "plt.tight_layout()\n"
    "plt.savefig(IMAGES / 'top_publishers.png', dpi=120, bbox_inches='tight')\n"
    "plt.show()"
)

# ---------------------------------------------------------------- Insights
md(
    "## 5. Key Business Insights\n"
    "\n"
    "Turning the numbers into plain-language takeaways."
)
code(
    "jp_top_genre = genre_region_pct['Japan'].idxmax()\n"
    "na_top_genre = genre_region_pct['North America'].idxmax()\n"
    "peak_year = int(yearly.idxmax())\n"
    "\n"
    "print('KEY INSIGHTS')\n"
    "print('=' * 55)\n"
    "print(f'1. \"{best_game[\"Name\"]}\" is the best-selling game of all time '\n"
    "      f'({best_game[\"Global_Sales\"]:.0f}M units).')\n"
    "print(f'2. {plat.index[0]} is the top-selling platform '\n"
    "      f'({plat.iloc[0]:,.0f}M units).')\n"
    "print(f'3. {genre.index[0]} is the best-selling genre overall.')\n"
    "print(f'4. Regional tastes differ: Japan over-indexes on {jp_top_genre}, '\n"
    "      f'while North America favors {na_top_genre}.')\n"
    "print(f'5. The industry (by this data) peaked around {peak_year}.')\n"
    "print(f'6. {pub.index[0]} is the top publisher '\n"
    "      f'({pub.iloc[0]:,.0f}M units).')"
)
md(
    "### Recommendations\n"
    "\n"
    "- **Localize by region.** The genre heatmap shows Japan and the West want "
    "different things — a global launch should tailor its lead titles per market "
    "rather than assume one hit fits all.\n"
    "- **Lead with proven genres** (Action, Sports, Shooter) in Western markets "
    "and **Role-Playing** for Japan.\n"
    "- **Watch platform lifecycles.** Sales concentrate on a few dominant "
    "platforms per era; timing a release to the platform's peak install base "
    "matters more than raw catalog size.\n"
    "\n"
    "---\n"
    "*Project #2 in my data-analytics portfolio — applying the full EDA workflow "
    "to a real, messy public dataset, with a focus on regional segmentation.*"
)

nb["cells"] = cells

out = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "notebooks",
    "game_sales_analysis.ipynb",
)
with open(out, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print(f"Wrote notebook: {out} ({len(cells)} cells)")

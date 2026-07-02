# 🎮 Video Game Sales Analysis (1980–2020)

An exploratory data analysis of **~16,600 video games** using a real, public
Kaggle dataset. This project applies the full data-analyst workflow — loading,
cleaning genuinely messy data, analyzing, visualizing, and communicating
insights — with a focus on **how gaming tastes differ across regions**.

> **Portfolio project #2 by Rickris Mariano.** Where my [first project](https://github.com/rickrismariano-dot/ecommerce-sales-analysis)
> used a dataset I generated, this one uses **real-world data** with authentic
> quality issues to clean.

**📂 Data source:** [Video Game Sales](https://www.kaggle.com/datasets/gregorut/videogamesales)
by GregorySmith on Kaggle (scraped from vgchartz.com). All sales are in
**millions of units**.

---

## 📊 Key Results

| Metric | Value |
|---|---|
| **Games analyzed** | 16,598 |
| **Total global sales** | 8,920 million units |
| **Best-selling game** | Wii Sports — 82.7M (Wii) |
| **Top platform** | PlayStation 2 — 1,256M |
| **Top genre** | Action — 1,751M |
| **Top publisher** | Nintendo — 1,787M |

**Top-line insights:**

1. **Wii Sports** is the best-selling game of all time (82.7M units) — bundled
   with the console, which shows how distribution drives sales.
2. **Regional tastes genuinely differ:** Japan over-indexes hard on
   **Role-Playing** (27.3% of its sales), while North America and Europe lean
   toward **Action** and **Shooter** titles.
3. **North America is the largest market** (4,393M units) — bigger than Europe
   (2,434M) and Japan (1,291M) combined-ish, so it dominates global totals.
4. The industry (in this data) **peaked around 2008**.

---

## 📈 Visualizations

### Genre Preference by Region — the standout insight
Each column shows what share of that region's sales each genre makes up. Notice
Japan's Role-Playing dominance versus the West's Action/Shooter lean.
![Genre by Region](images/genre_by_region_heatmap.png)

### Top Platforms
![Top Platforms](images/top_platforms.png)

### Sales by Genre
![Top Genres](images/top_genres.png)

### Industry Sales Over Time
![Sales Over Time](images/sales_over_time.png)

### Total Sales by Region
![Regional Share](images/regional_share.png)

### Top Publishers
![Top Publishers](images/top_publishers.png)

---

## 🧰 Tools Used

- **Python 3.11**
- **pandas** — loading, cleaning, aggregation
- **NumPy** — numeric operations
- **Matplotlib & Seaborn** — visualization (incl. the regional heatmap)
- **Jupyter Notebook** — analysis environment

---

## 📁 Project Structure

```
video-game-sales-analysis/
├── data/
│   └── vgsales.csv               # real Kaggle dataset (16,598 games)
├── notebooks/
│   └── game_sales_analysis.ipynb # the main analysis — start here
├── scripts/
│   ├── build_notebook.py         # builds the notebook structure
│   ├── inspect_data.py           # quick data-quality check
│   └── summary_stats.py          # prints the headline numbers
├── images/                       # exported charts
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run It Yourself

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download vgsales.csv from Kaggle (link above) into data/
#    (Kaggle requires a free account to download.)

# 3. Open the analysis
jupyter notebook notebooks/game_sales_analysis.ipynb
```

---

## 🔍 The Analysis Workflow

1. **Load & Inspect** — read the CSV, check shape, types, and quality.
2. **Clean** — handle 271 missing release years and 58 missing publishers;
   cast `Year` to a proper integer; restrict time analysis to the reliable
   1980–2017 range.
3. **Analyze & Visualize** — KPIs, top platforms/genres/publishers, industry
   growth over time, regional totals, and the genre-by-region heatmap.
4. **Communicate** — translate findings into business recommendations
   (localize launches by region, lead with proven genres, respect platform
   lifecycles).

---

*This project demonstrates working with real, imperfect public data and
segmenting analysis by market — a core data-analyst skill.*

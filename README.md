<!-- portfolio-language-guide -->
# synent-task3-netflixeda-ahmedaminbejaoui

**English** · [Deutsch](#deutsch) · [Français](#français)

Explore the synent-task3-netflixeda-ahmedaminbejaoui source code and existing documentation. · Jupyter Notebook

<details>
<summary>Deutsch</summary>

## Deutsch

Quellcode und vorhandene Dokumentation von synent-task3-netflixeda-ahmedaminbejaoui entdecken. · Jupyter Notebook

</details>

<details>
<summary>Français</summary>

## Français

Découvrir le code source et la documentation existante de synent-task3-netflixeda-ahmedaminbejaoui. · Jupyter Notebook

</details>

---

# Netflix Movies and TV Shows — Exploratory Data Analysis

**Author:** Ahmed Amin Bejaoui
**Task:** Synent Task 3 – Data Analysis / EDA

[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)](https://jupyter.org/)
[![pandas](https://img.shields.io/badge/pandas-2.x-green)](https://pandas.pydata.org/)

> 🎥 **Demo video:** *coming soon — link will be added here after upload*
> (YouTube / Loom / Drive link placeholder: `https://example.com/ma-video-netflix-eda`)

## Problem statement

Netflix manages a large catalog of Movies and TV Shows with heterogeneous metadata
(titles, directors, countries, ratings, genres, durations, release dates, platform arrival dates).

The goal of this project is to run a **complete, reproducible Exploratory Data Analysis (EDA)** that:

1. Assesses the quality of the raw catalog (missing values, duplicates, inconsistent formats).
2. Cleans the data without destroying information (no blanket `dropna()`).
3. Describes the catalog composition (Movies vs TV Shows, ratings, genres, countries).
4. Analyses temporal trends — distinguishing **original release year** from **year added to Netflix**.
5. Studies correlations carefully — keeping **movie minutes** and **TV seasons** as separate units.
6. Produces evidence-based key insights and exportable deliverables (figures + cleaned CSV).

Workflow followed:

```text
Raw data → understanding → data quality → cleaning → descriptive statistics
→ visualization → trend analysis → correlation → key insights → conclusion
```

## Dataset details

**File expected:** `data/netflix_titles.csv`

| Item | Detail |
|---|---|
| Rows | 7 787 titles (current local snapshot) |
| Columns | 12 |
| Columns list | `show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in, description` |
| Content types | Movie / TV Show |
| Period covered | Release years 1925–2020, added to Netflix 2008–2020 (in this snapshot) |

**Get the dataset (not committed to Git — link only):**

- Kaggle (reference, requires account): `https://www.kaggle.com/datasets/shivamb/netflix-shows`
- Direct CSV mirror used for this run (TidyTuesday): `https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2021/2021-04-20/netflix_titles.csv`
- See `data/README.md` for download instructions.

Download it into `data/` before running:

```powershell
# Windows PowerShell, from project root
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2021/2021-04-20/netflix_titles.csv" -OutFile "data/netflix_titles.csv"
```

> Note: the classic Kaggle snapshot contains ~8 807 rows. The TidyTuesday 2021 mirror used here
> contains 7 787 rows — results below correspond to that snapshot. Replace the CSV with your
> assignment's exact file to reproduce school numbers.

## Approach

### 1. Exploration
- Shape, column names, `df.info()`, `df.head()`, `df.describe(include="all")`.
- Missing-value counts **and** percentages, sorted worst-first.
- Duplicate checks: full rows + `show_id` uniqueness.

### 2. Cleaning (no blanket `dropna()`)
- Strip column names, drop fully duplicated rows only.
- Missing `director`, `country`, `rating` → `"Unknown"` (explicit, preserves rows).
- `date_added` → datetime (`errors="coerce"`) + derived `added_year`.
- Duration parsing kept **type-specific**:
  - `movie_duration_minutes` for Movies (`"93 min"` → `93`)
  - `tv_seasons` for TV Shows (`"4 Seasons"` → `4`)
- Derived `genre_count` and `country_count` per title.
- **Methodology fix:** earlier drafts correlated one mixed `duration_number` column
  (minutes + seasons together). This version correlates each unit **separately by content type**.

### 3. Analysis & visualization
- Univariate: content type, ratings (Top 10), genres (split + explode, Top 10), countries (multi-country split, Top 10).
- Trends: content by `release_year`, titles by `added_year`, Movies vs TV Shows over time.
- Correlation: two Pearson heatmaps (Movies / TV Shows) on `release_year, added_year, genre_count, country_count` + type-specific duration.
- All figures saved to `outputs/figures/` (9 PNGs) and embedded in the notebook.

### 4. Tooling
- `notebooks/netflix_eda.ipynb` — main deliverable (fully executed).
- `netflix_eda.py` — same analysis as a standalone script (saves to `outputs/figures/` + `data/netflix_cleaned.csv`).
- `requirements.txt` — `pandas>=2,<3, numpy, matplotlib, seaborn, jupyter, ipykernel`.

## Results

All values below are **computed dynamically** from the dataset — nothing is hard-coded.

| # | Insight |
|---|---|
| 1 | Movies represent **69.05%** of the catalog, TV Shows **30.95%**. |
| 2 | Most common known rating: **TV-MA** (2 863 titles), followed by TV-14 (1 931). |
| 3 | Most represented genre (split entries): **International Movies**. |
| 4 | Most represented country (multi-country split): **United States**. |
| 5 | Peak year of additions: **2019** with **2 136** titles added. |
| 6 | Movies — Pearson correlation `release_year ↔ duration (min)`: **-0.20** (weak negative linear association, **not causation**). |

### Figures

![Movies vs TV Shows](outputs/figures/content_type.png)
![Top ratings](outputs/figures/ratings_top10.png)
![Top genres](outputs/figures/genres_top10.png)
![Top countries](outputs/figures/countries_top10.png)
![Content by release year](outputs/figures/content_by_release_year.png)
![Titles added by year](outputs/figures/titles_added_by_year.png)
![Movies vs TV Shows by year](outputs/figures/movies_vs_tvshows_by_year.png)
![Correlation — Movies](outputs/figures/correlation_matrix_movies.png)
![Correlation — TV Shows](outputs/figures/correlation_matrix_tvshows.png)

### Deliverables generated

- `outputs/figures/*.png` — 9 charts (committed to Git).
- `data/netflix_cleaned.csv` — cleaned dataset (generated locally, ignored by Git, see `data/README.md`).
- Notebook outputs embedded in `notebooks/netflix_eda.ipynb`.

## Project structure

```text
synent-task3-netflix-eda-AhmedAminBejaoui/
├── data/
│   ├── README.md               # dataset download link + instructions
│   ├── netflix_titles.csv      # NOT committed — download via link above
│   └── netflix_cleaned.csv     # generated locally (git-ignored)
├── notebooks/
│   └── netflix_eda.ipynb       # main deliverable, fully executed
├── outputs/
│   └── figures/                # 9 PNG charts (committed)
├── netflix_eda.py              # standalone script version
├── requirements.txt
├── TASK3_CHECKLIST.md
├── .gitignore
└── README.md
```

## Installation

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Windows CMD:
# .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the notebook

```bash
jupyter notebook
# open notebooks/netflix_eda.ipynb → Run All
```

Or headless:

```bash
jupyter nbconvert --to notebook --execute notebooks/netflix_eda.ipynb --output notebooks/netflix_eda.ipynb --allow-errors
```

The notebook detects the project root automatically, whether it is launched
from the project root or from `notebooks/`, and always writes figures to
`outputs/figures/` and the cleaned CSV to `data/`.

## Run the Python script

```bash
python netflix_eda.py
```

## Video

🎥 Presentation video: **to be added**.

<!-- Replace the line below with your real link after upload -->
- Link: `https://example.com/ma-video-netflix-eda`

Suggested content: dataset intro (1 min) → cleaning choices (2 min) → key charts (3 min) → insights + limits (2 min).

## Reproducibility & limits

- Insights are computed at runtime; no hard-coded counts/percentages.
- Correlation ≠ causation (stated in notebook + script).
- Snapshot dependence: numbers above correspond to the 7 787-row TidyTuesday mirror.
  Re-run with your exact `netflix_titles.csv` for assignment-specific values.
- `pandas>=2.0` required (`datetime_is_numeric` removed — notebook uses `describe(include="all")`).

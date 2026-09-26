# Dataset — Netflix Titles

The raw CSV is **not committed** to Git (repo = link only).

## Expected file

```text
data/netflix_titles.csv
```

Columns:

```text
show_id, type, title, director, cast, country,
date_added, release_year, rating, duration, listed_in, description
```

## Download

Option A — TidyTuesday mirror (used for the current run, 7 787 rows, no account needed):

```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2021/2021-04-20/netflix_titles.csv" -OutFile "data/netflix_titles.csv"
```

Option B — Kaggle reference (~8 807 rows, account required):

- `https://www.kaggle.com/datasets/shivamb/netflix-shows`
- Download `netflix_titles.csv` and place it in this `data/` folder.

## Generated file (local only)

Running the notebook or `python netflix_eda.py` creates:

```text
data/netflix_cleaned.csv
```

It is git-ignored by design. Regenerate it locally after placing the raw CSV.

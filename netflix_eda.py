# -*- coding: utf-8 -*-
"""Task 3 – Netflix Exploratory Data Analysis (EDA)

Author: Ahmed Amin Bejaoui

The analysis follows:
raw data -> exploration -> data quality -> cleaning -> statistics ->
visualization -> trends -> correlation -> insights -> conclusion.
"""

from pathlib import Path
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 120)


# -----------------------------------------------------------------------------
# 1. Paths and helpers
# -----------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
FIGURES_DIR = BASE_DIR / "outputs" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)


def find_dataset():
    candidates = [
        DATA_DIR / "netflix_titles.csv",
        BASE_DIR.parent / "data" / "netflix_titles.csv",
        BASE_DIR / "netflix_titles.csv",
    ]
    for path in candidates:
        if path.exists():
            return path
    raise FileNotFoundError(
        "netflix_titles.csv was not found. Put it in the project's data/ folder."
    )


def save_figure(filename):
    path = FIGURES_DIR / filename
    plt.savefig(path, bbox_inches="tight", dpi=150)
    plt.close()
    print(f"Figure saved: {path.relative_to(BASE_DIR)}")


# -----------------------------------------------------------------------------
# 2. Data loading
# -----------------------------------------------------------------------------
dataset_path = find_dataset()
df = pd.read_csv(dataset_path)
print(f"Dataset loaded successfully from: {dataset_path}")
print("Rows before cleaning:", df.shape[0])
print("Columns:", df.shape[1])

print("\nFirst five rows:")
print(df.head())

print("\nColumns:")
for column in df.columns:
    print("-", column)

print("\nGeneral information:")
df.info()

# -----------------------------------------------------------------------------
# 3. Data quality checks
# -----------------------------------------------------------------------------
print("\nMissing values:")
missing_counts = df.isnull().sum()
print(missing_counts)

missing_percentage = (missing_counts / len(df) * 100).sort_values(ascending=False)
print("\nMissing-value percentages:")
print(missing_percentage)

print("\nDuplicate checks:")
print("Fully duplicated rows:", df.duplicated().sum())
if "show_id" in df.columns:
    print("Duplicated show_id:", df["show_id"].duplicated().sum())

# -----------------------------------------------------------------------------
# 4. Cleaning
# -----------------------------------------------------------------------------
# Normalize column names first.
df.columns = df.columns.str.strip()

# Remove fully duplicated rows only.
rows_before_duplicates = len(df)
df = df.drop_duplicates().copy()
print("\nRows removed as full duplicates:", rows_before_duplicates - len(df))

# Preserve data instead of dropping rows with missing values.
for column in ["director", "country", "rating"]:
    if column in df.columns:
        df[column] = df[column].fillna("Unknown")

# Convert dates safely.
if "date_added" in df.columns:
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
    df["added_year"] = df["date_added"].dt.year
else:
    df["added_year"] = np.nan

# IMPORTANT: duration has two different units.
# Movie -> minutes; TV Show -> seasons.
extracted_duration = df["duration"].astype("string").str.extract(r"(\d+)", expand=False)
extracted_duration = pd.to_numeric(extracted_duration, errors="coerce")

df["movie_duration_minutes"] = np.where(
    df["type"].eq("Movie"), extracted_duration, np.nan
)
df["tv_seasons"] = np.where(
    df["type"].eq("TV Show"), extracted_duration, np.nan
)

# Count genres and countries per title.
df["genre_count"] = (
    df["listed_in"]
    .fillna("")
    .astype("string")
    .str.split(", ")
    .apply(lambda values: len([v for v in values if v]))
)

df["country_count"] = (
    df["country"]
    .replace("Unknown", np.nan)
    .fillna("")
    .astype("string")
    .str.split(", ")
    .apply(lambda values: len([v for v in values if v]))
)

print("\nDataset after cleaning:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
df.info()

print("\nRemaining missing values:")
print(df.isnull().sum())

# -----------------------------------------------------------------------------
# 5. Descriptive statistics
# -----------------------------------------------------------------------------
print("\nDescriptive statistics:")
print(df.describe(include="all"))

print("\nRelease-year statistics:")
print(df["release_year"].describe())

# -----------------------------------------------------------------------------
# 6. Univariate analysis
# -----------------------------------------------------------------------------

# Movies vs TV Shows
content_type_counts = df["type"].value_counts()
content_type_percentages = df["type"].value_counts(normalize=True) * 100
print("\nContent type counts:")
print(content_type_counts)
print("\nContent type percentages:")
print(content_type_percentages.round(2))

plt.figure(figsize=(8, 5))
plt.bar(content_type_counts.index, content_type_counts.values)
plt.title("Number of Movies and TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Count")
save_figure("content_type.png")

# Ratings (ignore Unknown for the ranking)
rating_series = df["rating"].replace("Unknown", np.nan).dropna()
rating_counts = rating_series.value_counts().head(10)
print("\nTop ratings:")
print(rating_counts)

plt.figure(figsize=(10, 6))
plt.barh(rating_counts.index[::-1], rating_counts.values[::-1])
plt.title("Most Common Netflix Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")
save_figure("ratings_top10.png")

# Genres
all_genres = (
    df["listed_in"]
    .dropna()
    .astype("string")
    .str.split(", ")
    .explode()
    .str.strip()
)
top_genres = all_genres.value_counts().head(10)
print("\nTop genres:")
print(top_genres)

plt.figure(figsize=(10, 6))
plt.barh(top_genres.index[::-1], top_genres.values[::-1])
plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
save_figure("genres_top10.png")

# Countries: split multi-country cells so every listed country is counted.
all_countries = (
    df["country"]
    .replace("Unknown", np.nan)
    .dropna()
    .astype("string")
    .str.split(", ")
    .explode()
    .str.strip()
)
top_countries = all_countries.value_counts().head(10)
print("\nTop countries (split multi-country entries):")
print(top_countries)

plt.figure(figsize=(10, 6))
plt.barh(top_countries.index[::-1], top_countries.values[::-1])
plt.title("Top 10 Countries by Number of Netflix Titles")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
save_figure("countries_top10.png")

# -----------------------------------------------------------------------------
# 7. Trend analysis
# -----------------------------------------------------------------------------
content_by_release_year = df["release_year"].value_counts().sort_index()
plt.figure(figsize=(12, 6))
plt.plot(content_by_release_year.index, content_by_release_year.values)
plt.title("Netflix Content by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
save_figure("content_by_release_year.png")

added_by_year = df["added_year"].dropna().astype(int).value_counts().sort_index()
plt.figure(figsize=(10, 5))
plt.plot(added_by_year.index, added_by_year.values, marker="o")
plt.title("Netflix Titles Added by Year")
plt.xlabel("Year Added")
plt.ylabel("Number of Titles")
save_figure("titles_added_by_year.png")

# Movies vs TV Shows by release year.
type_year = pd.crosstab(df["release_year"], df["type"])
type_year.plot(figsize=(12, 6))
plt.title("Movies vs TV Shows by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
save_figure("movies_vs_tvshows_by_year.png")

# -----------------------------------------------------------------------------
# 8. Correlation analysis — kept type-specific for duration
# -----------------------------------------------------------------------------
correlation_columns_common = ["release_year", "added_year", "genre_count", "country_count"]

movie_df = df[df["type"].eq("Movie")].copy()
movie_corr_columns = correlation_columns_common + ["movie_duration_minutes"]
movie_correlation = movie_df[movie_corr_columns].corr(numeric_only=True)

print("\nMovie correlation matrix:")
print(movie_correlation)

plt.figure(figsize=(9, 7))
sns.heatmap(movie_correlation, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1)
plt.title("Correlation Matrix – Movies")
save_figure("correlation_matrix_movies.png")

tv_df = df[df["type"].eq("TV Show")].copy()
tv_corr_columns = correlation_columns_common + ["tv_seasons"]
tv_correlation = tv_df[tv_corr_columns].corr(numeric_only=True)

print("\nTV Show correlation matrix:")
print(tv_correlation)

plt.figure(figsize=(9, 7))
sns.heatmap(tv_correlation, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1)
plt.title("Correlation Matrix – TV Shows")
save_figure("correlation_matrix_tvshows.png")

# -----------------------------------------------------------------------------
# 9. Dynamic key insights — no hard-coded result values
# -----------------------------------------------------------------------------
movie_share = content_type_percentages.get("Movie", 0.0)
tv_share = content_type_percentages.get("TV Show", 0.0)

insights = []
insights.append(
    f"Movies represent {movie_share:.2f}% of the dataset, while TV Shows represent {tv_share:.2f}%."
)

if not rating_counts.empty:
    top_rating = rating_counts.index[0]
    top_rating_count = int(rating_counts.iloc[0])
    insights.append(
        f"The most common known content rating is {top_rating}, with {top_rating_count} titles."
    )

if not top_genres.empty:
    insights.append(
        f"The most represented genre is {top_genres.index[0]}, based on split genre entries."
    )

if not top_countries.empty:
    insights.append(
        f"The most represented country is {top_countries.index[0]} when multi-country cells are split into individual countries."
    )

if not added_by_year.empty:
    peak_year = int(added_by_year.idxmax())
    peak_count = int(added_by_year.max())
    insights.append(
        f"The highest number of titles added in a single year represented in the dataset is {peak_count}, occurring in {peak_year}."
    )

# Add a cautious correlation interpretation without claiming causation.
if "movie_duration_minutes" in movie_correlation.columns:
    value = movie_correlation.loc["release_year", "movie_duration_minutes"]
    if pd.notna(value):
        insights.append(
            f"For Movies, the Pearson correlation between release year and duration in minutes is {value:.2f}; this describes a linear association in the dataset and does not establish causation."
        )

print("\nKEY INSIGHTS")
for index, insight in enumerate(insights[:6], start=1):
    print(f"{index}. {insight}")

# -----------------------------------------------------------------------------
# 10. Save cleaned dataset
# -----------------------------------------------------------------------------
cleaned_path = DATA_DIR / "netflix_cleaned.csv"
df.to_csv(cleaned_path, index=False)
print(f"\nCleaned dataset saved: {cleaned_path}")
print("\nEDA completed successfully.")

# Netflix Content Analysis - SAM AI Technologies Internship (Task 1)
# Works as a normal script (python netflix_analysis.py) or cell-by-cell in
# VS Code / Jupyter (each "# %%" line starts a new cell).

# %% 1. Import libraries
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")
Path("outputs").mkdir(exist_ok=True)

# %% 2. Load the dataset (download netflix_titles.csv from Kaggle into data/)
df = pd.read_csv("data/netflix_titles.csv")
print("Shape:", df.shape)
print(df.head())
print(df.info())

# %% 3. Data cleaning
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()
df["country"] = df["country"].fillna("Unknown")
df["listed_in"] = df["listed_in"].fillna("Unknown")
df["type"] = df["type"].str.strip()

# %% 4. Objective 1 - Total number of Movies vs TV Shows
total_titles = len(df)
type_counts = df["type"].value_counts()
print(f"Total titles: {total_titles}")
print(type_counts)

# %% 5. Objective 2 - Top 10 countries producing the most titles
# A title can have several countries ("United States, India"), so split and explode.
countries = (
    df.loc[df["country"] != "Unknown", "country"]
    .str.split(",")
    .explode()
    .str.strip()
)
countries = countries[countries != ""]
top_countries = countries.value_counts().head(10)
print(top_countries)

# %% 6. Objective 3 - Most popular genres
# "listed_in" holds comma-separated genres, so split and explode as well.
genres = (
    df.loc[df["listed_in"] != "Unknown", "listed_in"]
    .str.split(",")
    .explode()
    .str.strip()
)
top_genres = genres.value_counts().head(10)
print(top_genres)

# %% 7. Visualization 1 - Movies vs TV Shows (bar + pie)
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

sns.barplot(x=type_counts.index, y=type_counts.values, ax=axes[0],
            hue=type_counts.index, palette=["#E50914", "#221F1F"], legend=False)
axes[0].set_title("Movies vs TV Shows (Bar Chart)")
axes[0].set_xlabel("Type")
axes[0].set_ylabel("Number of Titles")
for i, v in enumerate(type_counts.values):
    axes[0].text(i, v, str(v), ha="center", va="bottom", fontweight="bold")

axes[1].pie(type_counts.values, labels=type_counts.index, autopct="%1.1f%%",
            startangle=90, colors=["#E50914", "#221F1F"])
axes[1].set_title("Movies vs TV Shows (Pie Chart)")

plt.tight_layout()
plt.savefig("outputs/01_movies_vs_tvshows.png", dpi=150)
plt.show()

# %% 8. Visualization 2 - Top 10 countries (bar chart)
plt.figure(figsize=(10, 6))
sns.barplot(x=top_countries.values, y=top_countries.index,
            hue=top_countries.index, palette="Reds_r", legend=False)
plt.title("Top 10 Countries by Number of Netflix Titles")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("outputs/02_top10_countries.png", dpi=150)
plt.show()

# %% 9. Visualization 3 - Top 10 genres (bar chart)
plt.figure(figsize=(10, 6))
sns.barplot(x=top_genres.values, y=top_genres.index,
            hue=top_genres.index, palette="Blues_r", legend=False)
plt.title("Top 10 Most Popular Genres on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()
plt.savefig("outputs/03_top10_genres.png", dpi=150)
plt.show()

# %% 10. Visualization 4 - Genre share (pie chart, top 5 + Others)
top5 = genres.value_counts().head(5)
others = genres.value_counts().iloc[5:].sum()
pie_data = pd.concat([top5, pd.Series({"Others": others})])

plt.figure(figsize=(8, 8))
plt.pie(pie_data.values, labels=pie_data.index, autopct="%1.1f%%", startangle=90)
plt.title("Genre Distribution (Top 5 vs Others)")
plt.tight_layout()
plt.savefig("outputs/04_genre_pie.png", dpi=150)
plt.show()

# %% 11. Bonus - Titles added per year, split by type
df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")
df["year_added"] = df["date_added"].dt.year
yearly = df.groupby(["year_added", "type"]).size().unstack(fill_value=0)

yearly.plot(kind="bar", stacked=True, figsize=(12, 6),
            color=["#E50914", "#221F1F"])
plt.title("Titles Added to Netflix per Year")
plt.xlabel("Year Added")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("outputs/05_titles_per_year.png", dpi=150)
plt.show()

# %% 12. Key insights (printed so you can copy them into your report / LinkedIn post)
print("\n===== KEY INSIGHTS =====")
print(f"1. Total titles analysed: {total_titles}")
print(f"2. Movies: {type_counts.get('Movie', 0)} "
      f"({type_counts.get('Movie', 0) / total_titles:.1%}) | "
      f"TV Shows: {type_counts.get('TV Show', 0)} "
      f"({type_counts.get('TV Show', 0) / total_titles:.1%})")
print(f"3. Top country: {top_countries.index[0]} ({top_countries.iloc[0]} titles)")
print(f"4. Top genre: {top_genres.index[0]} ({top_genres.iloc[0]} titles)")

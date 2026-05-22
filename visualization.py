import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Clean missing values
df['country'] = df['country'].fillna("Unknown")
df['rating'] = df['rating'].fillna("Unknown")

sns.set_style("whitegrid")

# -----------------------
# Graph 1
# Movies vs TV Shows
# -----------------------

plt.figure(figsize=(6,5))

sns.countplot(x='type', data=df)

plt.title("Movies vs TV Shows")

plt.savefig("movies_vs_tvshows.png")

plt.show()

# -----------------------
# Graph 2
# Top Countries
# -----------------------

plt.figure(figsize=(10,6))

df['country'].value_counts().head(10).plot(kind='bar')

plt.title("Top Countries")

plt.xticks(rotation=45)

plt.savefig("top_countries.png")

plt.show()

# -----------------------
# Graph 3
# Ratings
# -----------------------

plt.figure(figsize=(10,6))

df['rating'].value_counts().head(10).plot(kind='bar')

plt.title("Ratings Distribution")

plt.xticks(rotation=45)

plt.savefig("ratings_distribution.png")

plt.show()

# -----------------------
# Graph 4
# Release Years
# -----------------------

plt.figure(figsize=(10,6))

df['release_year'].value_counts().head(15).plot(kind='bar')

plt.title("Content Released Per Year")

plt.savefig("content_per_year.png")

plt.show()

print("Visualization Task Completed")
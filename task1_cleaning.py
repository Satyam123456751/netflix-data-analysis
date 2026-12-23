import pandas as pd

# Step 1: Import
df = pd.read_csv("Dataset.csv")
print("Shape:", df.shape)

# Step 2: Missing values ("Not Given" is a hidden missing value)
text_cols = df.columns.drop("release_year")
df[text_cols] = df[text_cols].apply(lambda s: s.str.strip())
print("'Not Given' count:\n", (df == "Not Given").sum())
df[["director", "country"]] = df[["director", "country"]].replace("Not Given", "Unknown")
df = df.fillna("Unknown")

# Step 3: Duplicates (same content under a different show_id)
before = len(df)
df = df.drop_duplicates(subset=df.columns.drop("show_id"))
print("Duplicates removed:", before - len(df))

# Step 4: Standardize Type, Rating, Country and dates
df["type"] = df["type"].replace({"movie": "Movie", "tv show": "TV Show"})
df["rating"] = df["rating"].str.upper().replace({"UR": "NR"})  # both mean unrated
df["date_added"] = pd.to_datetime(df["date_added"], format="%m/%d/%Y")
df["year_added"] = df["date_added"].dt.year

# Step 5: Export
df.to_csv("netflix_cleaned.csv", index=False)
print("Final shape:", df.shape)
print("Latest date added:", df["date_added"].max().date())

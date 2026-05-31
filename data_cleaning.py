import pandas as pd

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Fill missing values
df["country"] = df["country"].fillna("Unknown")
df["date_added"] = df["date_added"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")
df["duration"] = df["duration"].fillna("Unknown")

# Remove duplicate rows
df = df.drop_duplicates()

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Convert date_added to datetime
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

# Save cleaned dataset
df.to_csv("cleaned_netflix_titles.csv", index=False)

print("Data cleaning completed successfully!")
print("Cleaned dataset saved as cleaned_netflix_titles.csv")
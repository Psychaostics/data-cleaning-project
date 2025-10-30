import kagglehub

# Download latest version
path = kagglehub.dataset_download("shivamb/netflix-shows")

print("Path", path)

# ===============================
# 📊 Data Cleaning & Visualization Project
# Author: Zain Ul Abideen
# ===============================

# 1️⃣ Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Make visuals look nicer
plt.style.use('seaborn-v0_8')
sns.set_palette("pastel")

# 2️⃣ Load Dataset
# (Change the filename to your dataset)
df = pd.read_csv("U:\\New folder\\Python\\netflix_titles.csv")

# Basic info
print("Dataset shape:", df.shape)
print("\nFirst 5 rows:",df.head())

# 3️⃣ Initial Exploration
print("\nDataset Info:")
df.info()

print("\nMissing values per column:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

# 4️⃣ Handle Duplicates
df.drop_duplicates(inplace=True)

# 5️⃣ Handle Missing Values
# Example: fill or drop depending on context
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna(df['rating'].mode()[0])
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# 6️⃣ Fix Inconsistencies
# Example: Standardize text formatting
if 'country' in df.columns:
    df['country'] = df['country'].str.title()

# 7️⃣ Feature Engineering (Optional)
# Extract year from date_added
if 'date_added' in df.columns:
    df['year_added'] = df['date_added'].dt.year

# 8️⃣ Sanity Check after Cleaning
print("\nAfter cleaning:")
print(df.isnull().sum())

# 9️⃣ Exploratory Data Analysis (EDA)
# Example visuals — adjust per dataset

# Countplot of Movie vs TV Show
if 'type' in df.columns:
    sns.countplot(x='type', data=df)
    plt.title("Count of Movies vs TV Shows")
    plt.show()

# Top 10 countries by number of titles
if 'country' in df.columns:
    top_countries = df['country'].value_counts().head(10)
    top_countries.plot(kind='bar')
    plt.title("Top 10 Countries with Most Titles")
    plt.ylabel("Count")
    plt.show()

# Content added by year
if 'year_added' in df.columns:
    df['year_added'].value_counts().sort_index().plot(kind='line')
    plt.title("Content Added Over the Years")
    plt.xlabel("Year")
    plt.ylabel("Number of Titles")
    plt.show()

# 10️⃣ Save Cleaned Dataset
df.to_csv("cleaned_dataset.csv", index=False)
print("\n✅ Cleaned dataset saved as 'cleaned_dataset.csv'")

# 11️⃣ Summary Output
print("\n📋 Summary:")
print(f"Final dataset shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print("Cleaning and visualization complete.")

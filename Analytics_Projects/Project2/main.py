
# ============================================================
# PROJECT TITLE: IGN - GAME REVIEWS ANALYSIS
# ============================================================

# =====================================================================
# IMPORTS  (everything the project needs, with the reason for each)
# =====================================================================

import pandas as pd                 # to load the CSV and work with tables (DataFrame)
import numpy as np                  # for maths: np.diff, np.arange, np.polyfit
import matplotlib.pyplot as plt     # to draw and save the graphs
import os                           # to create the "graphs" folder

# Create folder to save all graphs
os.makedirs("IGN_Graphs", exist_ok=True)

# ============================================================
# SCENARIO 1: DATA LOADING & PREPROCESSING
# ============================================================

'''
Question:
You are given the ign.csv dataset containing game reviews. 

Tasks: 
1. Load the dataset using Pandas. 
2. Display: 
     First 5 rows (head()) 
     Last 5 rows (tail()) 
     Shape of dataset 
3. Remove the unnecessary column: 
    "Unnamed: 0" (index column) 
4. Check for missing values in: 
     score, genre, platform 
5. Handle missing values: 
    Fill numeric column score with mean 
    Fill categorical column genre with mode 
6. Ensure correct data types: 
      score → float 
      release_year, release_month, release_day → integer
'''

print("\n========== SCENARIO 1: DATA LOADING & PREPROCESSING ==========")

# 1. Load dataset
df = pd.read_csv("ign.csv")

# 2. Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Display last 5 rows
print("\nLast 5 Rows:")
print(df.tail())

# Display shape
print("\nDataset Shape:")
print(df.shape)

# 3. Remove unnecessary column
if "Unnamed: 0" in df.columns:
    df=df.drop(columns=["Unnamed: 0"])

# 4. Check missing values
print("\nMissing Values:")
for col in ["score", "genre", "platform"]:
    if col in df.columns:
        print(col, ":", df[col].isnull().sum())

# 5. Handle missing values

# Fill score with mean
if "score" in df.columns:
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df["score"] = df["score"].fillna(df["score"].mean())

# Fill genre with mode
if "genre" in df.columns:
    mode_value = df["genre"].mode()
    if not mode_value.empty:
        df["genre"] = df["genre"].fillna(mode_value[0])

# 6. Ensure correct data types

df["score"] = df["score"].astype(float)

for col in ["release_year", "release_month", "release_day"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

        # Fill missing dates before converting to integer
        df[col] = df[col].fillna(0).astype(int)

print("\nUpdated Data Types:")
print(df.dtypes)

print("\nPreprocessed Dataset:")
print(df.head())


# ============================================================
# SCENARIO 2: LINE GRAPH (SCORE TREND) + SAVE
# ============================================================

'''
Question:
You want to analyze how game scores change over time. 

Tasks: 
1. Group data by release_year. 
2. Calculate average score per year using Pandas. 
3. Convert results into NumPy arrays. 
4. Plot a line graph: 
      X-axis → release_year 
      Y-axis → average score 
5. Add: 
     Title: "Average Game Score Over Years" 
     Axis labels 
6. Save the graph: plt.savefig("avg_score_trend.png")
'''

print("\n========== SCENARIO 2: SCORE TREND ==========")

# 1. Group data by release_year
# 2. Calculate average score per year

yearly_scores = df.groupby("release_year")["score"].mean()

# Remove invalid year if represented by 0
yearly_scores = yearly_scores[yearly_scores.index > 0]

# 3. Convert into NumPy arrays
years = yearly_scores.index.to_numpy()
avg_scores = yearly_scores.to_numpy()

print("\nAverage Score Per Year:")
print(yearly_scores)

# 4. Plot line graph
plt.figure(figsize=(12, 6))

plt.plot(years, avg_scores, marker="o", linewidth=2)

# 5. Add title and labels
plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")

plt.grid(True)
plt.tight_layout()

# 6. Save graph
plt.savefig("IGN_Graphs/avg_score_trend.png")

plt.show()
plt.close()


# ============================================================
# SCENARIO 3: FILTERING + BAR CHART + SAVE
# ============================================================

'''
Questions:
You want to compare top platforms. 

Tasks: 
1. Filter dataset where: 
       score > 7 
2. Count number of high-rated games per platform. 
3. Select top 10 platforms using Pandas. 
4. Convert data into NumPy arrays. 
5. Plot a bar chart: 
      X-axis → platform 
      Y-axis → count of games 
6. Rotate x-axis labels for readability. 
Save the graph: plt.savefig("top_platforms_bar.png")
'''

print("\n========== SCENARIO 3: TOP PLATFORMS ==========")

# 1. Filter games where score > 7
high_rated = df[df["score"] > 7]

# 2. Count high-rated games per platform
platform_counts = high_rated.groupby("platform").size()

# 3. Select top 10 platforms
top_platforms = platform_counts.sort_values(
    ascending=False
).head(10)

print("\nTop 10 Platforms:")
print(top_platforms)

# 4. Convert into NumPy arrays
platforms = top_platforms.index.to_numpy()
counts = top_platforms.to_numpy()

# 5. Plot bar chart
plt.figure(figsize=(12, 6))

plt.bar(platforms, counts)

plt.title("Top 10 Platforms with High-Rated Games")
plt.xlabel("Platform")
plt.ylabel("Number of Games")

# 6. Rotate x-axis labels
plt.xticks(rotation=45)

plt.tight_layout()

# Save graph
plt.savefig("IGN_Graphs/top_platforms_bar.png")

plt.show()
plt.close()


# ============================================================
# SCENARIO 4: AGGREGATION + PIE CHART + SAVE
# ============================================================

'''
Questions:

You want to analyze genre distribution. 

Tasks: 
1. Count the number of games per genre. 
2. Select top 5 genres using Pandas. 
3. Prepare labels and values. 
4. Plot a pie chart: 
       Labels → genre 
       Values → count 
5. Add percentage labels (autopct). 
Save the graph: plt.savefig("genre_distribution.png")
'''

print("\n========== SCENARIO 4: GENRE DISTRIBUTION ==========")

# 1. Count games per genre
genre_counts = df["genre"].value_counts()

# 2. Select top 5 genres
top_genres = genre_counts.head(5)

print("\nTop 5 Genres:")
print(top_genres)

# 3. Prepare labels and values
labels = top_genres.index.to_numpy()
values = top_genres.to_numpy()

# 4. Plot pie chart
plt.figure(figsize=(9, 7))

plt.pie(
    values,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Top 5 Game Genres Distribution")

# Save graph
plt.savefig("IGN_Graphs/genre_distribution.png")

plt.show()
plt.close()


# ============================================================
# SCENARIO 5: ADVANCED ANALYSIS + MULTIPLE GRAPHS
# ============================================================

print("\n========== SCENARIO 5: ADVANCED ANALYSIS ==========")


# ------------------------------------------------------------
# PART 1: FEATURE ENGINEERING
# ------------------------------------------------------------

'''
1. Create a new column: 
   score_category: 
       score >= 9 → "Excellent" 
       7 <= score < 9 → "Good" 
       < 7 → "Average" 
2. Convert editors_choice: 
       Y → 1, N → 0
'''

print("\n--- PART 1: FEATURE ENGINEERING ---")

# 1. Create score_category column

df["score_category"] = np.where(
    df["score"] >= 9,
    "Excellent",
    np.where(
        df["score"] >= 7,
        "Good",
        "Average"
    )
)

# 2. Convert editors_choice Y -> 1, N -> 0

if "editors_choice" in df.columns:
    df["editors_choice_numeric"] = (
        df["editors_choice"]
        .astype(str)
        .str.strip()
        .str.upper()
        .map({"Y": 1, "N": 0})
    )

print("\nUpdated Dataset:")
print(df[["score", "score_category"]].head())

if "editors_choice" in df.columns:
    print(df[["editors_choice", "editors_choice_numeric"]].head())


# ------------------------------------------------------------
# PART 2: NUMPY ANALYSIS
# ------------------------------------------------------------

'''
Use NumPy to: 
Calculate yearly score growth using np.diff() on average yearly scores
'''

print("\n--- PART 2: NUMPY ANALYSIS ---")

# Calculate yearly average scores
yearly_avg = df.groupby("release_year")["score"].mean()

# Remove invalid year
yearly_avg = yearly_avg[yearly_avg.index > 0]

# Convert to NumPy array
year_values = yearly_avg.index.to_numpy()
score_values = yearly_avg.to_numpy()

# Calculate yearly score growth using np.diff()
yearly_growth = np.diff(score_values)

print("\nYearly Average Scores:")
print(yearly_avg)

print("\nYearly Score Growth:")
print(yearly_growth)

print("\nYear-to-Year Score Changes:")
for i in range(len(yearly_growth)):
    print(
        year_values[i], "to", year_values[i + 1],
        ":", round(yearly_growth[i], 3)
    )


# ------------------------------------------------------------
# PART 3: VISUALIZATIONS
# ------------------------------------------------------------

# GRAPH 1: LINE GRAPH
# Average score per release year

print("\n--- LINE GRAPH ---")

plt.figure(figsize=(12, 6))

plt.plot(
    year_values,
    score_values,
    marker="o",
    linewidth=2
)

plt.title("Average Game Score Trend")
plt.xlabel("Release Year")
plt.ylabel("Average Score")

plt.grid(True)
plt.tight_layout()

plt.savefig("IGN_Graphs/score_trend.png")

plt.show()
plt.close()


# GRAPH 2: STACKED BAR CHART
# Score category per release year

print("\n--- STACKED BAR CHART ---")

category_data = df.pivot_table(
    index="release_year",
    columns="score_category",
    values="score",
    aggfunc="count",
    fill_value=0
)

# Remove invalid year
category_data = category_data[category_data.index > 0]

# Ensure all categories exist
category_data = category_data.reindex(
    columns=["Average", "Good", "Excellent"],
    fill_value=0
)

category_data.plot(
    kind="bar",
    stacked=True,
    figsize=(14, 7)
)

plt.title("Score Category Distribution by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Games")

plt.legend(title="Score Category")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("IGN_Graphs/score_category_stacked.png")

plt.show()
plt.close()


# GRAPH 3: HISTOGRAM
# Score distribution

print("\n--- HISTOGRAM ---")

plt.figure(figsize=(10, 6))

plt.hist(
    df["score"],
    bins=15,
    edgecolor="black"
)

plt.title("Distribution of Game Scores")
plt.xlabel("Score")
plt.ylabel("Number of Games")

plt.grid(axis="y")
plt.tight_layout()

plt.savefig("IGN_Graphs/score_distribution.png")

plt.show()
plt.close()


# ------------------------------------------------------------
# PART 4: SAVE ALL GRAPHS
# ------------------------------------------------------------

'''
plt.savefig("score_trend.png") 
plt.savefig("score_category_stacked.png") 
plt.savefig("score_distribution.png")
'''

print("\n--- PART 4: SAVED GRAPHS ---")

print("1. avg_score_trend.png")
print("2. top_platforms_bar.png")
print("3. genre_distribution.png")
print("4. score_trend.png")
print("5. score_category_stacked.png")
print("6. score_distribution.png")


# ------------------------------------------------------------
# PART 5: FINAL INSIGHTS
# ------------------------------------------------------------

'''
Identify: 
● Which years had highest scores 
● Whether high scores increased over time 
● If editors_choice correlates with high scores
'''

print("\n========== FINAL INSIGHTS ==========")

# 1. Which year had the highest average score?

highest_year = yearly_avg.idxmax()
highest_score = yearly_avg.max()

print("\nYear with Highest Average Score:")
print(highest_year, "with score:", round(highest_score, 2))


# 2. Whether high scores increased over time?

if len(yearly_growth) > 0:
    positive_growth = np.sum(yearly_growth > 0)
    negative_growth = np.sum(yearly_growth < 0)

    print("\nScore Growth Analysis:")
    print("Years with score increase:", positive_growth)
    print("Years with score decrease:", negative_growth)

    if yearly_growth.mean() > 0:
        print("Overall average score trend: Increasing")
    elif yearly_growth.mean() < 0:
        print("Overall average score trend: Decreasing")
    else:
        print("Overall average score trend: Stable")


# 3. Editors choice correlation with high scores

if "editors_choice_numeric" in df.columns:

    valid_data = df.dropna(
        subset=["editors_choice_numeric", "score"]
    ).copy()

    # Calculate correlation
    correlation = valid_data[
        "editors_choice_numeric"
    ].corr(valid_data["score"])

    print("\nEditors Choice and Score Correlation:")
    print(round(correlation, 3))

    # Compare average scores
    editor_avg = valid_data.groupby(
        "editors_choice_numeric"
    )["score"].mean()

    print("\nAverage Scores:")
    print("Not Editors Choice (N):",
          round(editor_avg.get(0, np.nan), 2))

    print("Editors Choice (Y):",
          round(editor_avg.get(1, np.nan), 2))

    if correlation > 0:
        print("Positive correlation between Editors Choice and score.")
    elif correlation < 0:
        print("Negative correlation between Editors Choice and score.")
    else:
        print("No linear correlation between Editors Choice and score.")

print("\n========== PROJECT COMPLETED SUCCESSFULLY ==========")
print("All graphs are saved inside the IGN_Graphs folder.")

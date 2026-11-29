
#   ======================  RAILS & GAUGES  ============================
#
#   PROJECT NAME : RAILS & GAUGES - A Data Journey Along the Tracks
#   DATASET      : railway_gauges.csv  (Year, Broad / Metre / Narrow Gauge, Total)
#   TOOLS USED   : Pandas (data), NumPy (maths), Matplotlib (graphs)
#   STORY: Railway tracks come in different widths called "gauges".
#          In this project we load the data, clean it, draw graphs and
#          finally answer one big question:
#          "Is the railway moving towards ONE dominant gauge?"
#
#          _______       _______       _______       _______
#     ____|_______|_____|_______|_____|_______|_____|_______|____
#     ====o=o===========o=o===========o=o===========o=o==========
#
#   HOW TO RUN : keep this main.py and the CSV file in the same folder, then
#                python main.py
#   NOTE       : All graphs are saved automatically inside a folder called
#                "graphs"
# =====================================================================


# =====================================================================
# IMPORTS  (everything the project needs, with the reason for each)
# =====================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# ============================================================
# CREATE FOLDER TO SAVE GRAPHS
# ============================================================

folder_name = "Railway_Graphs"

os.makedirs(folder_name, exist_ok=True)

print("Railway_Graphs folder created successfully!")

# ============================================================
# SCENARIO 1: BASIC DATA LOADING AND CLEANING
# ============================================================

'''
Question:
You are given a CSV file containing railway gauge data.

Tasks:
1. Load the dataset into a Pandas DataFrame.
2. Display the first 5 rows and column names.
3. Check for missing values and replace them with 0.
4. Convert all gauge columns into numeric types.
'''

print("\n========== SCENARIO 1 ==========")

# Load dataset

df = pd.read_csv("railway_gauges.csv")

# Display first 5 rows

print("\nFirst 5 Rows:")
print(df.head())

# Display column names

print("\nColumn Names:")
print(df.columns.tolist())

# Check missing values

print("\nMissing Values:")
print(df.isnull().sum())

# Replace missing values with 0

df = df.fillna(0)

# Convert gauge columns into numeric types

gauge_columns = [
    'Broad Gauge',
    'Metre Gauge',
    'Narrow Gauge',
    'Total'
]

for col in gauge_columns:
    df[col] = pd.to_numeric(
        df[col], errors='coerce'
    ).fillna(0)

# Display cleaned dataset

print("\nCleaned Dataset:")
print(df.head())

print("\nScenario 1 Completed Successfully!")


# ============================================================
# SCENARIO 2: SIMPLE VISUALIZATION
# ============================================================

'''
Question:
You want a quick understanding of total railway track growth.

Tasks:
1. Extract Year and Total columns.
2. Plot a line graph showing Total tracks over years.
3. Add title, X-axis and Y-axis labels.
4. Identify whether the trend is increasing or decreasing.
'''

print("\n========== SCENARIO 2 ==========")

# Extract Year and Total columns

year = df['Year']
total = df['Total']

# Create line graph

plt.figure(figsize=(12, 6))

plt.plot(
    year,
    total,
    marker='o',
    color='blue',
    label='Total Railway Tracks'
)

# Add title and labels

plt.title("Total Railway Track Growth Over Years")
plt.xlabel("Year")
plt.ylabel("Total Track Length")

plt.legend()
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()

# Save graph

plt.savefig(
    os.path.join(
        folder_name,
        "Graph1_Total_Growth.png"
    ),
    dpi=300,
    bbox_inches='tight'
)

# Display graph

plt.show()
plt.close()

# Identify increasing or decreasing trend

if total.iloc[-1] > total.iloc[0]:

    print("Trend: Railway track growth is increasing.")

elif total.iloc[-1] < total.iloc[0]:

    print("Trend: Railway track growth is decreasing.")

else:

    print("Trend: Railway track growth is stable.")

print("Graph 1 Saved Successfully!")


# ============================================================
# SCENARIO 3: FILTERING AND BAR CHART
# ============================================================

'''
Question:
You are asked to analyze modern railway expansion.

Tasks:
1. Filter the dataset for years after 2000.
2. Select Broad Gauge, Metre Gauge and Narrow Gauge.
3. Plot a grouped bar chart.
4. Add legend and proper labels.
5. Identify which gauge dominates in recent years.
'''

print("\n========== SCENARIO 3 ==========")

# Extract starting year

start_year = pd.to_numeric(
    df['Year'].astype(str).str[:4],
    errors='coerce'
)

# Filter years after 2000

recent_df = df[start_year > 2000].copy()

# Display filtered dataset

print("\nRailway Data After 2000:")
print(recent_df)

# Select required columns

recent_gauges = recent_df[
    [
        'Year',
        'Broad Gauge',
        'Metre Gauge',
        'Narrow Gauge'
    ]
]

# Create grouped bar chart

recent_gauges.set_index('Year').plot(
    kind='bar',
    figsize=(12, 6),
    width=0.8
)

# Add title and labels

plt.title("Comparison of Railway Gauges After 2000")
plt.xlabel("Year")
plt.ylabel("Track Length")

plt.legend(title="Gauge Types")
plt.xticks(rotation=45)
plt.grid(axis='y')
plt.tight_layout()

# Save graph

plt.savefig(
    os.path.join(
        folder_name,
        "Graph2_Gauge_Comparison.png"
    ),
    dpi=300,
    bbox_inches='tight'
)

# Display graph

plt.show()
plt.close()

# Identify dominant gauge

if not recent_df.empty:

    latest = recent_df.iloc[-1]

    dominant = latest[
        [
            'Broad Gauge',
            'Metre Gauge',
            'Narrow Gauge'
        ]
    ].idxmax()

    print("\nDominant Gauge:", dominant)

else:

    print("No data available after 2000.")

print("Graph 2 Saved Successfully!")


# ============================================================
# SCENARIO 4: FEATURE ENGINEERING AND PIE CHART
# ============================================================

'''
Question:
You want to analyze the contribution of each gauge type.

Tasks:
1. Calculate total sum of each gauge across all years.
2. Create a new Series or DataFrame for totals.
3. Plot a pie chart showing percentage contribution.
4. Add percentage labels using autopct.
5. Interpret which gauge contributes the most.
'''

print("\n========== SCENARIO 4 ==========")

# Calculate total sum of each gauge

gauge_totals = df[
    [
        'Broad Gauge',
        'Metre Gauge',
        'Narrow Gauge'
    ]
].sum()

# Display gauge totals

print("\nTotal Gauge Contributions:")
print(gauge_totals)

# Create new DataFrame

gauge_df = pd.DataFrame({
    'Gauge Type': gauge_totals.index,
    'Total Length': gauge_totals.values
})

print("\nGauge Summary:")
print(gauge_df)

# Create pie chart

plt.figure(figsize=(8, 8))

plt.pie(
    gauge_totals,
    labels=gauge_totals.index,
    autopct='%1.2f%%',
    startangle=90,
    shadow=True
)

plt.title("Percentage Contribution of Railway Gauges")

plt.tight_layout()

# Save graph

plt.savefig(
    os.path.join(
        folder_name,
        "Graph3_Gauge_Contribution.png"
    ),
    dpi=300,
    bbox_inches='tight'
)

# Display graph

plt.show()
plt.close()

# Identify highest contribution

print("\nHighest Contribution:")
print(gauge_totals.idxmax())

print("Graph 3 Saved Successfully!")


# ============================================================
# SCENARIO 5: ADVANCED ANALYSIS AND MULTIPLE GRAPHS
# ============================================================

'''
Question:
You are asked to perform a complete analysis of railway trends.

Tasks:
1. Create percentage columns for all gauges.
2. Use NumPy np.diff() to calculate yearly growth.
3. Plot line graph for all gauges.
4. Plot stacked bar chart.
5. Identify highest growth years and declining gauges.
6. Provide final conclusion.
'''

print("\n========== SCENARIO 5 ==========")


# ------------------------------------------------------------
# TASK 1: CREATE NEW PERCENTAGE COLUMNS
# ------------------------------------------------------------

df['% Broad Gauge'] = np.where(
    df['Total'] != 0,
    df['Broad Gauge'] / df['Total'] * 100,
    0
)

df['% Metre Gauge'] = np.where(
    df['Total'] != 0,
    df['Metre Gauge'] / df['Total'] * 100,
    0
)

df['% Narrow Gauge'] = np.where(
    df['Total'] != 0,
    df['Narrow Gauge'] / df['Total'] * 100,
    0
)

print("\nPercentage Contribution:")

print(
    df[
        [
            'Year',
            '% Broad Gauge',
            '% Metre Gauge',
            '% Narrow Gauge'
        ]
    ]
)


# ------------------------------------------------------------
# TASK 2: CALCULATE YEARLY GROWTH USING NUMPY
# ------------------------------------------------------------

df['Yearly Growth'] = np.diff(
    df['Total'],
    prepend=np.nan
)

print("\nYearly Railway Track Growth:")

print(
    df[
        ['Year', 'Yearly Growth']
    ]
)

# Identify highest growth

valid_growth = df.dropna(
    subset=['Yearly Growth']
)

if not valid_growth.empty:

    highest_index = valid_growth[
        'Yearly Growth'
    ].idxmax()

    print("\nYear With Highest Growth:")

    print(
        df.loc[highest_index, 'Year']
    )

    print("\nHighest Growth Value:")

    print(
        df.loc[highest_index, 'Yearly Growth']
    )


# ------------------------------------------------------------
# TASK 3: LINE GRAPH FOR ALL GAUGES
# ------------------------------------------------------------

plt.figure(figsize=(12, 6))

plt.plot(
    df['Year'],
    df['Broad Gauge'],
    marker='o',
    label='Broad Gauge'
)

plt.plot(
    df['Year'],
    df['Metre Gauge'],
    marker='o',
    label='Metre Gauge'
)

plt.plot(
    df['Year'],
    df['Narrow Gauge'],
    marker='o',
    label='Narrow Gauge'
)

# Add title and labels

plt.title("Railway Gauge Trends Over Years")
plt.xlabel("Year")
plt.ylabel("Track Length")

plt.legend()
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()

# Save graph

plt.savefig(
    os.path.join(
        folder_name,
        "Graph4_Gauge_Trends.png"
    ),
    dpi=300,
    bbox_inches='tight'
)

# Display graph

plt.show()
plt.close()

print("Graph 4 Saved Successfully!")


# ------------------------------------------------------------
# TASK 4: STACKED BAR CHART
# ------------------------------------------------------------

df.set_index('Year')[
    [
        'Broad Gauge',
        'Metre Gauge',
        'Narrow Gauge'
    ]
].plot(
    kind='bar',
    stacked=True,
    figsize=(14, 7)
)

# Add title and labels

plt.title("Railway Gauge Composition Over Years")
plt.xlabel("Year")
plt.ylabel("Track Length")

plt.legend(title="Gauge Types")
plt.xticks(rotation=90)
plt.grid(axis='y')
plt.tight_layout()

# Save graph

plt.savefig(
    os.path.join(
        folder_name,
        "Graph5_Stacked_Bar.png"
    ),
    dpi=300,
    bbox_inches='tight'
)

# Display graph

plt.show()
plt.close()

print("Graph 5 Saved Successfully!")


# ------------------------------------------------------------
# TASK 5: IDENTIFY DECLINING GAUGES
# ------------------------------------------------------------

print("\nGauge Decline Analysis:")

for col in [
    'Broad Gauge',
    'Metre Gauge',
    'Narrow Gauge'
]:

    first_value = df[col].iloc[0]
    last_value = df[col].iloc[-1]

    if last_value < first_value:

        print(col, "is Decreasing.")

    elif last_value > first_value:

        print(col, "is Increasing.")

    else:

        print(col, "is Stable.")


# ============================================================
# FINAL CONCLUSION
# ============================================================

print("\n========== FINAL CONCLUSION ==========")

first_year = df.iloc[0]
last_year = df.iloc[-1]

print("\nFirst Recorded Year:", first_year['Year'])
print("Last Recorded Year:", last_year['Year'])

print("\nBroad Gauge Change:")
print(last_year['Broad Gauge'] - first_year['Broad Gauge'])

print("\nMetre Gauge Change:")
print(last_year['Metre Gauge'] - first_year['Metre Gauge'])

print("\nNarrow Gauge Change:")
print(last_year['Narrow Gauge'] - first_year['Narrow Gauge'])

# Identify dominant gauge in latest year

gauge_columns = [
    'Broad Gauge',
    'Metre Gauge',
    'Narrow Gauge'
]

dominant_gauge = last_year[gauge_columns].idxmax()

print("\nDominant Gauge:", dominant_gauge)

print("\nIs the railway system shifting towards a single dominant gauge?")

print("YES - The dataset shows a shift towards Broad Gauge.")


# ============================================================
# SAVE FINAL ANALYSIS DATASET
# ============================================================

df.to_csv(
    os.path.join(
        folder_name,
        "Railway_Final_Analysis.csv"
    ),
    index=False
)

print("\nFinal Analysis Dataset Saved Successfully!")


# ============================================================
# DISPLAY ALL SAVED FILES
# ============================================================

print("\n========== PROJECT FILES ==========")

for file in os.listdir(folder_name):

    print(file)

print("\nAll 5 Graphs Saved Successfully!")

print("Folder Name:", folder_name)

print("\n========== PROJECT COMPLETED SUCCESSFULLY ==========")


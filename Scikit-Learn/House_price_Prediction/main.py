# ============================================================
# HOUSE PRICE PREDICTION USING SEVEN MACHINE LEARNING ALGORITHMS
# Dataset : kc_house_data.csv  (King County house sales)
# Target  : price
# ============================================================

# Importing required libraries
import numpy as np                  # For numerical operations
import pandas as pd                 # For handling datasets

# Loading dataset
# (If your file is Excel, use: pd.read_excel("kc_house_data.xlsx"))
dataset = pd.read_csv("kc_house_data.csv")   # Read CSV file
print(dataset.head())                        # Display first 5 rows

# ------------------------------------------------------------
# Data Preprocessing
# ------------------------------------------------------------
# Remove rows that have missing values
dataset = dataset.dropna()

# date looks like "20141013T000000" -> take only the year of sale
dataset['sale_year'] = dataset['date'].str[:4].astype(int)

# House age at the time of sale (newer houses are usually worth more)
dataset['house_age'] = dataset['sale_year'] - dataset['yr_built']

# 1 if the house was ever renovated, otherwise 0
dataset['renovated'] = (dataset['yr_renovated'] > 0).astype(int)

# Drop columns that do not help the model:
# id      -> just a label, no pattern
# date    -> replaced by sale_year
# zipcode -> it is a code, not a real number (98178 is not "bigger" than 98125)
dataset = dataset.drop(['id', 'date', 'zipcode', 'yr_built', 'yr_renovated'], axis=1)

# Selecting features (X) and target (y)
X = dataset.drop('price', axis=1).values    # Everything except price
y = dataset['price'].values                 # Price we want to predict

# Display shape of data
print('-'*80)
print(f'Shape of X is {X.shape}\nShape of y is {y.shape}')

# Splitting dataset into training and testing sets
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

print('-'*80)
print(f"Length of X_train: {len(X_train)}\nLength of X_test: {len(X_test)}")
print(f"Length of y_train: {len(y_train)}\nLength of y_test: {len(y_test)}")

# -----------------------------
# Feature Scaling
# -----------------------------
# sqft_lot (e.g. 50000) is much bigger than bedrooms (e.g. 3).
# Scaling brings all columns to the same range: Mean = 0, Std = 1
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()

X_train = sc.fit_transform(X_train)   # Learn mean/std from training data and scale it
X_test = sc.transform(X_test)         # Only scale test data (do NOT fit again)

# ------------------------------------------------------------
# Metrics used to check how good each model is
# ------------------------------------------------------------
# R2 Score : 1.0 = perfect, 0 = very bad (higher is better)
# MAE      : average error in price (lower is better)
# RMSE     : like MAE but punishes big mistakes more (lower is better)
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

results = {}   # To store the score of every model for the final comparison

def evaluate(name, model):
    model.fit(X_train, y_train)          # Train model
    y_pred = model.predict(X_test)       # Predict test data
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    results[name] = r2
    print('\n' + '-'*20 + name + '-'*20)
    print(model)
    print(f"R2 Score : {r2:.2%}")
    print(f"MAE      : {mae:,.0f}")
    print(f"RMSE     : {rmse:,.0f}")

# ============================================================
# 1. Support Vector Regression (SVR)
# ============================================================
# Regression version of SVM. It fits a line/curve that keeps
# most data points within a small margin.
# House prices are very large numbers (hundreds of thousands),
# so we use a big C value (C = how strictly the model must fit).
from sklearn.svm import SVR
evaluate("1. Support Vector Regression", SVR(C=1_000_000))

# ============================================================
# 2. Linear Regression
# ============================================================
# Draws the best straight line:
# Price = a*Feature1 + b*Feature2 + ... + c
from sklearn.linear_model import LinearRegression
evaluate("2. Linear Regression", LinearRegression())

# ============================================================
# 3. K-Nearest Neighbors Regressor
# ============================================================
# Finds the 5 most similar houses and averages their prices.
from sklearn.neighbors import KNeighborsRegressor
evaluate("3. K-Nearest Neighbors", KNeighborsRegressor())

# ============================================================
# 4. Decision Tree Regressor
# ============================================================
# Splits data into branches like a flowchart and gives an
# average price at the end of each branch.
from sklearn.tree import DecisionTreeRegressor
evaluate("4. Decision Tree", DecisionTreeRegressor(random_state=0))

# ============================================================
# 5. Random Forest Regressor
# ============================================================
# Builds many decision trees and averages their answers.
from sklearn.ensemble import RandomForestRegressor
evaluate("5. Random Forest", RandomForestRegressor(random_state=0))

# ============================================================
# 6. Gradient Boosting Regressor
# ============================================================
# Builds trees one after another. Each new tree fixes the
# mistakes of the previous tree.
from sklearn.ensemble import GradientBoostingRegressor
evaluate("6. Gradient Boosting", GradientBoostingRegressor(random_state=0))

# ============================================================
# 7. Ridge Regression
# ============================================================
# Linear Regression with a penalty on big coefficients,
# which keeps the model simple and stable.
from sklearn.linear_model import Ridge
evaluate("7. Ridge Regression", Ridge())

# ------------------------------------------------------------
# Final comparison
# ------------------------------------------------------------
print('\n' + '='*60)
print("FINAL COMPARISON (R2 Score, higher is better)")
print('='*60)
for name, score in sorted(results.items(), key=lambda x: x[1], reverse=True):
    print(f"{name:35s} {score:.2%}")
best = max(results, key=results.get)
print(f"\nBest model: {best}")

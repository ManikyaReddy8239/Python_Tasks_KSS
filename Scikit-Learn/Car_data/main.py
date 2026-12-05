# ============================================================
# CAR PRICE PREDICTION USING MACHINE LEARNING
# Dataset : cardata.csv
# Target  : Selling_Price
# ============================================================

# Importing required libraries
import numpy as np                  # For numerical operations
import pandas as pd                 # For handling datasets

# Loading dataset
dataset = pd.read_csv("cardata.csv")    # Read CSV file
print(dataset.head())                   # Display first 5 rows

# ------------------------------------------------------------
# Data Preprocessing
# ------------------------------------------------------------
# Car_Name has too many different values, so we drop it.
# Year is converted to Car_Age (newer cars are worth more).
dataset['Car_Age'] = 2026 - dataset['Year']
dataset = dataset.drop(['Car_Name', 'Year'], axis=1)

# Machines understand only numbers, so text columns are converted
# into 0/1 columns (this is called One-Hot Encoding).
dataset = pd.get_dummies(dataset, columns=['Fuel_Type', 'Seller_Type', 'Transmission'],
                         drop_first=True)

# Selecting features (X) and target (y)
X = dataset.drop('Selling_Price', axis=1).values   # Everything except price
y = dataset['Selling_Price'].values                # Price we want to predict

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
# Kms_Driven (e.g. 50000) is much bigger than Owner (0 or 1).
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
    print(f"MAE      : {mae:.2f}")
    print(f"RMSE     : {rmse:.2f}")

# ============================================================
# 1. Support Vector Regression (SVR)
# ============================================================
# Regression version of SVM. It fits a line/curve that keeps
# most data points within a small margin.
from sklearn.svm import SVR
evaluate("1. Support Vector Regression", SVR())

# ============================================================
# 2. Linear Regression
# ============================================================
# Regression version of Logistic Regression. It draws the best
# straight line: Price = a*Feature1 + b*Feature2 + ... + c
from sklearn.linear_model import LinearRegression
evaluate("2. Linear Regression", LinearRegression())

# ============================================================
# 3. K-Nearest Neighbors Regressor
# ============================================================
# Naive Bayes only works for classes (categories), not prices,
# so we use KNN. It finds the 5 most similar cars and averages
# their prices.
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
# More accurate and less overfitting than one tree.
from sklearn.ensemble import RandomForestRegressor
evaluate("5. Random Forest", RandomForestRegressor(random_state=0))

# ============================================================
# 6. Gradient Boosting Regressor  (NEW)
# ============================================================
# Builds trees one after another. Each new tree fixes the
# mistakes of the previous tree.
from sklearn.ensemble import GradientBoostingRegressor
evaluate("6. Gradient Boosting", GradientBoostingRegressor(random_state=0))

# ============================================================
# 7. Ridge Regression  (NEW)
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

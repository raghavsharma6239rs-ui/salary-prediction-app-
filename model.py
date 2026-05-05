# model.py

import pandas as pd
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

# -------- Load dataset --------
data = pd.read_csv("salary_data.csv")

X = data[['YearsExperience']]
y = data['Salary']

# -------- Check if models exist --------
if os.path.exists("linear_model.pkl") and os.path.exists("poly_model.pkl"):

    linear_model = joblib.load("linear_model.pkl")
    poly_model = joblib.load("poly_model.pkl")
    poly = joblib.load("poly_transform.pkl")

else:
    # -------- Train models --------
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Linear Regression
    linear_model = LinearRegression()
    linear_model.fit(X_train, y_train)

    # Polynomial Regression
    poly = PolynomialFeatures(degree=2)
    X_poly = poly.fit_transform(X)

    X_train_poly, X_test_poly, y_train, y_test = train_test_split(
        X_poly, y, test_size=0.2, random_state=42
    )

    poly_model = LinearRegression()
    poly_model.fit(X_train_poly, y_train)

    # -------- Save models --------
    joblib.dump(linear_model, "linear_model.pkl")
    joblib.dump(poly_model, "poly_model.pkl")
    joblib.dump(poly, "poly_transform.pkl")


# -------- Prediction Functions --------

def predict_linear(years):
    return linear_model.predict(
        pd.DataFrame([[years]], columns=['YearsExperience'])
    )[0]


def predict_polynomial(years):
    X_val = poly.transform([[years]])
    return poly_model.predict(X_val)[0]
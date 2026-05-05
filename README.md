# Customer Churn Prediction End-to-End Data Science Project

## Project Overview

This project builds an end-to-end machine learning solution to predict customer churn in a telecom company. The goal is to identify customers who are likely to leave and understand the main factors driving churn so that the business can improve customer retention strategies.

The project covers the full data science workflow:
- data understanding
- data cleaning
- exploratory data analysis
- feature preprocessing
- model building
- model comparison
- model interpretation
- model saving
- deployment with Streamlit

---

## Business Problem

Customer churn is a major business challenge because losing existing customers is often more expensive than retaining them. The objective of this project is to predict whether a customer is likely to churn and highlight the factors most strongly associated with churn.

This kind of solution can help a business:
- identify high-risk customers early
- improve retention campaigns
- understand the drivers behind churn
- make more targeted business decisions

---

## Dataset

The project uses a telecom customer churn dataset from Kaggle.

The dataset contains customer-level information such as:
- demographic details
- account information
- subscribed services
- billing and payment details
- churn outcome

### Target Variable
- `churn_label`

### Examples of features used
- gender
- senior_citizen
- partner
- dependents
- tenure_months
- internet_service
- online_security
- tech_support
- contract
- payment_method
- monthly_charges
- total_charges

---

## Project Workflow

### 1. Data Understanding
The dataset was first explored to understand:
- number of rows and columns
- feature names
- data types
- missing values
- duplicate records
- target class distribution

### 2. Data Cleaning
The cleaning process included:
- standardizing column names to lowercase with underscores
- converting data types where needed
- removing unnecessary identifier columns
- removing leakage columns such as:
  - `churn_value`
  - `churn_score`
  - `churn_reason`
- dropping less useful geographic columns for the first modeling version
- saving a cleaned version of the dataset for modeling

### 3. Exploratory Data Analysis
EDA was used to identify important churn patterns across customer groups and service categories.

Key analyses included:
- churn distribution
- churn rate by contract type
- churn rate by internet service
- churn rate by payment method
- churn rate by paperless billing
- churn rate by senior citizen status
- relationship between churn and tenure
- relationship between churn and billing variables

### 4. Data Preparation for Modeling
Before training models:
- the target variable was encoded into binary format
- features and target were separated
- train-test split was applied
- numerical and categorical columns were identified
- preprocessing pipelines were built using:
  - median imputation and scaling for numeric columns
  - most-frequent imputation and one-hot encoding for categorical columns

### 5. Model Building
The following models were trained and compared:
- Logistic Regression
- Random Forest
- Balanced Logistic Regression

### 6. Model Interpretation
Feature importance was analyzed using logistic regression coefficients to understand the strongest churn drivers.

### 7. Deployment
The final selected model was saved using `joblib` and integrated into a Streamlit app for interactive churn prediction.

---

## Exploratory Data Analysis Findings

Several important churn patterns were found during analysis:

- Customers with **month-to-month contracts** had the highest churn rate.
- Customers with **two-year contracts** had the lowest churn rate.
- Customers using **fiber optic internet** showed higher churn than DSL customers.
- Customers using **electronic check** had the highest churn among payment methods.
- Customers with **shorter tenure** were more likely to churn.
- Customers without **online security** or **tech support** showed higher churn.
- Customers with **dependents** were less likely to churn.

These findings were later supported by the model interpretation results.

---

## Model Comparison

Three models were evaluated on the test set.

### Logistic Regression
- Accuracy: **0.802**
- ROC-AUC: **0.849**
- Churn Precision: **0.644**
- Churn Recall: **0.570**
- Churn F1: **0.604**

### Random Forest
- Accuracy: **0.806**
- ROC-AUC: **0.851**
- Churn Precision: **0.663**
- Churn Recall: **0.543**
- Churn F1: **0.597**

### Balanced Logistic Regression
- Accuracy: **0.743**
- ROC-AUC: **0.849**
- Churn Precision: **0.510**
- Churn Recall: **0.781**
- Churn F1: **0.617**

---

## Final Model Choice

The final selected model was **Balanced Logistic Regression**.

### Why this model was chosen
Although Random Forest achieved slightly higher accuracy and ROC-AUC, Balanced Logistic Regression was chosen because it significantly improved **churn recall**.

For churn prediction, recall is especially important because:
- missing a true churner can mean losing a customer
- identifying more at-risk customers is valuable for retention efforts

Balanced Logistic Regression improved churn recall from about **57%** to about **78%**, making it the better business-oriented model for this use case.

---

## Key Churn Drivers

The final model identified several features associated with higher churn risk:

### Features associated with higher churn
- no dependents
- month-to-month contract
- fiber optic internet service
- electronic check payment method
- no online security
- no tech support
- higher total charges

### Features associated with lower churn
- longer tenure
- having dependents
- two-year contract
- DSL internet service
- no paperless billing

These results aligned well with the exploratory data analysis and helped explain model behavior in business terms.

---

## Streamlit App

A Streamlit app was built to make the model interactive.

The app allows a user to:
- enter customer information
- submit the input
- receive a churn prediction
- view the churn probability

This turns the project from a notebook-based analysis into a simple deployable application.

---

## Tech Stack

- Python
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- joblib
- Streamlit
- VS Code
- Jupyter Notebook

---

## Project Structure

```bash
customer-churn-project/
│
├── app/
│   └── streamlit_app.py
├── data/
│   ├── raw/
│   └── processed/
├── models/
│   └── final_churn_model.joblib
├── notebooks/
│   ├── 01_exploration_and_cleaning.ipynb
│   └── 02_modeling.ipynb
├── reports/
│   └── figures/
├── requirements.txt
└── README.md
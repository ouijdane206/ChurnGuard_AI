# ChurnGuard AI – Customer Churn Prediction

## 1. Project Overview

ChurnGuard AI is a machine learning project designed to predict customer churn in the telecommunications industry.

The application analyzes customer information and estimates the probability that a customer will cancel their subscription.

## 2. Dataset

The project uses the IBM Telco Customer Churn dataset.

- Total customers: 7,043
- Target variable: Churn
- Classes: Yes and No
- Original features: customer demographics, services, contracts and billing information.

## 3. Methodology

The project follows these steps:

1. Data exploration and visualization.
2. Data cleaning and preparation.
3. Train, validation and test split.
4. Numerical preprocessing using imputation and standardization.
5. Categorical preprocessing using imputation and One-Hot Encoding.
6. Model training and comparison.
7. Model evaluation.
8. Model serialization using Joblib.
9. Deployment using Streamlit.

## 4. Machine Learning Models

Two classification algorithms were tested:

- Logistic Regression
- Random Forest

Logistic Regression was selected based on its validation F1-score and recall for the churn class.

## 5. Final Model Performance

### Test Results

- Accuracy: 74.74%
- Precision: 51.65%
- Recall: 77.94%
- F1-score: 62.13%

The model detects a substantial proportion of customers likely to churn. However, some predictions are false positives.

## 6. Web Application

The Streamlit application allows users to:

- Enter customer information.
- Obtain a churn prediction.
- View the estimated churn probability.
- Receive a simple interpretation of the result.

The application loads the saved model without retraining it.

## 7. Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Streamlit
- Joblib
- Jupyter Notebook

## 8. Project Structure

```text
ChurnGuard_AI/
├── app.py
├── requirements.txt
├── README.md
├── data/
├── models/
├── notebooks/
└── reports/
```

## 9. Installation and Execution

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 10. Conclusion

ChurnGuard AI demonstrates how machine learning can help identify customers at risk of leaving a telecommunications service and support customer retention strategies.
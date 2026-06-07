# Customer Churn Analysis & Prediction System

This project is based on customer churn analysis. The main goal of this project is to understand why customers leave a service and which type of customers are more likely to churn.

I worked on this project using Python, Power BI and Machine Learning. First, I cleaned the customer dataset using Python. After that, I created an interactive Power BI dashboard to analyze churn patterns, customer risk segments and revenue loss. I also trained a machine learning model to predict whether a customer is likely to churn or not.

---

## Project Objective

The objective of this project is to analyze customer data and find important reasons behind customer churn.

Main objectives:

* Find overall churn rate
* Identify customer groups with high churn
* Analyze churn by contract type, payment method, internet service and tenure
* Find high-risk customers
* Calculate revenue loss due to churn
* Suggest retention strategies
* Build a machine learning model for churn prediction

---

## Dataset

The dataset used in this project is a telecom customer churn dataset.

It contains customer-related information such as:

* Customer ID
* Gender
* Senior Citizen
* Partner and Dependents
* Tenure
* Phone Service
* Internet Service
* Online Security
* Tech Support
* Contract Type
* Payment Method
* Monthly Charges
* Total Charges
* Churn Status

Target column:

```text
Churn
```

The churn column tells whether the customer has left the service or not.

---

## Tools and Technologies Used

* Python
* Pandas
* Scikit-learn
* Joblib
* Power BI
* CSV Dataset
* Machine Learning
* Random Forest Classifier

---

## Project Workflow

```text
Raw Dataset
     ↓
Data Cleaning
     ↓
Feature Engineering
     ↓
Power BI Dashboard
     ↓
Churn Risk Analysis
     ↓
Revenue Loss Analysis
     ↓
Machine Learning Prediction
     ↓
Final Insights and Recommendations
```

---

## Data Cleaning

I used Python for cleaning the dataset.

Main cleaning steps:

* Loaded the CSV file using Pandas
* Converted `TotalCharges` column into numeric format
* Filled missing values in `TotalCharges`
* Created `ChurnFlag` column for calculation
* Created `TenureGroup` column
* Created `MonthlyChargeGroup` column
* Created `CustomerStatus` column
* Created clean dataset for Power BI

New columns created:

```text
ChurnFlag
TenureGroup
MonthlyChargeGroup
SeniorCitizenLabel
CustomerStatus
Risk Level
```

---

## Power BI Dashboard

The Power BI dashboard contains 3 pages.

---

## Page 1: Customer Retention & Churn Analysis Overview

This page gives the overall summary of customer churn.

It includes:

* Total Customers
* Churned Customers
* Retained Customers
* Churn Rate
* Average Monthly Charges

Charts used:

* Churn Rate by Contract Type
* Churn Rate by Payment Method
* Churned Customers by Internet Service
* Churn Rate by Tenure Group
* Churn Rate by Senior Citizen

This page helped me understand the overall churn situation and the major customer segments where churn is high.

---

## Page 2: Churn Risk Analysis

This page focuses on customer risk segmentation.

I divided customers into three risk levels:

```text
High Risk
Medium Risk
Low Risk
```

Risk level was created using customer behavior such as:

* Contract type
* Monthly charges
* Tenure group
* Payment method
* Internet service

Charts used:

* Customers by Risk Level
* Churn Rate by Risk Level
* Total Customers by Contract and Risk Level
* High Risk Customers by Payment Method
* High Risk Customer Details Table

This page is useful for identifying customers who need attention before they leave the service.

---

## Page 3: Revenue Loss and Retention Strategy

This page shows the business impact of churn.

It includes:

* Total Monthly Revenue
* Revenue from Churned Customers
* Revenue from Retained Customers
* Revenue at Risk

Charts used:

* Revenue Loss by Contract Type
* Revenue Loss by Payment Method
* Revenue Loss by Internet Service
* Revenue Distribution by Risk Level

I also added a retention strategy table to suggest possible actions for reducing churn.

---

## Machine Learning Model

I also created a churn prediction model using Random Forest Classifier.

The model predicts whether a customer is likely to churn or not based on customer details.

Features used in the model:

* Gender
* Senior Citizen
* Partner
* Dependents
* Tenure
* Phone Service
* Internet Service
* Online Security
* Online Backup
* Device Protection
* Tech Support
* Streaming TV
* Streaming Movies
* Contract
* Paperless Billing
* Payment Method
* Monthly Charges
* Total Charges

Model used:

```text
Random Forest Classifier
```

Model accuracy:

```text
79.21%
```

The model was saved as:

```text
churn_model.pkl
```

---

## Prediction Example

For a new customer, the model can predict:

```text
Prediction: Churn Likely
Churn Probability: 75%
```

or

```text
Prediction: Churn Not Likely
Churn Probability: 20%
```

This prediction can help businesses take action before losing customers.

---

## Key Insights

Some important insights from the analysis:

* Month-to-month contract customers have the highest churn rate.
* Customers using electronic check payment method show high churn.
* Fiber optic users contribute a major part of churned revenue.
* Customers with low tenure are more likely to churn.
* High monthly charges can increase churn risk.
* High-risk customers need special retention plans.
* Long-term contract customers have lower churn.

---

## Business Recommendations

Based on the analysis, these actions can help reduce churn:

* Offer discounts to month-to-month customers for yearly plans.
* Promote automatic payment methods instead of electronic check.
* Improve customer support for fiber optic users.
* Provide onboarding support for new customers.
* Give loyalty offers to high monthly charge customers.
* Focus more on high-risk customer segments.
* Use prediction model to identify churn risk early.

---

## Project Structure

```text
Customer-Churn-Analysis/
│
├── dataset/
│   ├── churn_data.csv
│   └── cleaned_churn_data.csv
│
├── model/
│   ├── train_model.py
│   ├── predict_customer.py
│   └── churn_model.pkl
│
├── dashboard/
│   ├── customer_churn_dashboard.pbix
│   └── project_report.pdf
│
├── images/
│   ├── overview_dashboard.png
│   ├── churn_risk_analysis.png
│   └── revenue_strategy.png
│
├── README.md
└── requirements.txt
└──churn_cleaning.py

```

---

## How to Run the ML Model

First install the required libraries:

```bash
pip install pandas scikit-learn joblib
```

Run the training file:

```bash
python train_model.py
```

After training, the model file will be created:

```text
churn_model.pkl
```

To test prediction:

```bash
python predict_customer.py
```

---

## Requirements

```text
pandas
scikit-learn
joblib
```

---

## Final Conclusion

This project helped me understand how customer churn analysis works in a real business case. I analyzed customer behavior, identified high-risk customers, calculated revenue loss and created retention strategies.

The Power BI dashboard gives a clear view of churn patterns and business impact. The machine learning model adds a prediction part, which can help identify customers who may leave in the future.

Overall, this project combines data cleaning, dashboard analysis, risk segmentation, revenue analysis and machine learning prediction in one complete workflow.

🛡️ FACE MASK DETECTION SYSTEM

Internship Details

Field	           Details
Intern ID	           CITS2674
Intern Name	      PAVAN KUMAR VERMA
Duration	           4 Weeks
Project Name	      CUSTOMER CHURN ANALYSIS DASHBOARD

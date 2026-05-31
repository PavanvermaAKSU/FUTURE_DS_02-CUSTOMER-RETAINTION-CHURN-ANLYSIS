import pandas as pd
import joblib

# Saved model load
model = joblib.load("churn_model.pkl")

# New customer data
new_customer = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "No",
    "Dependents": "No",
    "tenure": 5,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "Yes",
    "StreamingMovies": "Yes",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 90.50,
    "TotalCharges": 452.50
}

df_new = pd.DataFrame([new_customer])

# Prediction
prediction = model.predict(df_new)[0]
probability = model.predict_proba(df_new)[0][1]

if prediction == 1:
    print("Prediction: Churn Likely")
else:
    print("Prediction: Churn Not Likely")

print("Churn Probability:", round(probability * 100, 2), "%")
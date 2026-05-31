import pandas as pd

df = pd.read_csv("churn_data.csv")

print("Dataset shape : ",df.shape)
print("\n Columns: ")
print(df.columns)

print("\n Missing values")
print(df.isnull().sum())

#change into numeric
df["Totalcharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

#missing value into 0 form readable
df["Totalcharges"] = df["TotalCharges"].fillna(0)

#convert seniorcitzen 0/1 into readable form
df["Seniorcitizenlabel"] = df["SeniorCitizen"].map({
    "NO" : 0,
    "YES" : 1
})

#new column churnflag
df["churnFlag"]= df["Churn"].map({
    "Yes":1,
    "No":0
})

#create tenure group

def tenure_group(tenure):
    if tenure<= 12:
        return "0-12 Months"
    elif tenure <= 24:
        return "13-24 Months"
    elif tenure <= 48:
        return "25-48 Months"
    else:
        return "49+ Months"
    
df["TenureGroup"] = df["tenure"].apply(tenure_group)

#create monthly charges group
def monthly_charge_group(charge):
    if charge <= 30:
        return "low"
    elif charge <= 70:
        return "Medium"
    else:
        return "High"
    
df["Monthlychargegroup"] = df["MonthlyCharges"].apply(monthly_charge_group)

#create customer churn status
df["costumerstatus"] = df["Churn"].map({
    "yes":"churned",
    "No":"retained"
})

df.to_csv("cleaned_churn_data.csv",index=False)

print("\n Cleaning successfully completed")
print("cleaned file save as cleaned_churn_data.csv")

#Quick analysis
total_customers = len(df)
churned_customers = df["churnFlag"].sum()
retained_customers = total_customers - churned_customers
churn_rate = (churned_customers/total_customers)*100

print("\n-----basic churn summary------")
print("total customers :",total_customers)
print("churned_customers",churned_customers)
print("retained_customers",retained_customers)
print("churn_rate",churn_rate)

print("\n=== Churn by contact===")
print(df.groupby("Contract")["churnFlag"].mean()*100)

print("\n ---Churn by payment mode---")
print(df.groupby("PaymentMethod")["churnFlag"].mean()*100)

print("\n---- Churn by internet service ----- ")
print(df.groupby("InternetService")["churnFlag"].mean()*100)

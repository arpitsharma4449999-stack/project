import pandas as pd
df = pd.read_csv("telecom_customers.csv")

churn_rate = (df["Churn"]=="Yes").mean() *100
print("churn rate:", round(churn_rate,2), "%")

revenue_loss = df[df["Churn"]=="Yes"]["MonthlyCharges"].sum()
print("Monthly Revenue Lost:", revenue_loss)
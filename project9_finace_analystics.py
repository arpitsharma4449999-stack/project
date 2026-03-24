#============PROJECT GOAL===============
#TO MAKE A FIANANCE ANALYSTICS AND FORECASTIG SYSTEM

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data ={
    "month":["jan", "feb", "mar", "apr", "may", "jun"],
    "income":[35000, 36000, 37000, 38000, 40000, 42000],
    "rent":[12000, 12000,12000,12000,12000,12000],
    "food":[6000,6200,6500,6700,6500,6900],
    "travel":[2000,2500,2300,2600,2000,3200],
    "shopping":[3000,2800,3500,3300,4000,4200],
    "investment":[4000,4500,5000,5500,6000,6500]
}

df = pd.DataFrame(data)
print(df)

#core calculation

expense_cal = ["rent","food","travel","shopping"]

df["total_expense"]= df[expense_cal].sum(axis=1)
df["savings"]= df["income"] - df["total_expense"] - df["investment"]

df["saving_rate%"] = np.round((df["savings"]/ df["income"])*100, 2)

#health score
df["health_score"] = np.round(
    (df["saving_rate%"]*2)+
    (df["investment"]/1000)-
    (df["shopping"]/1000),
    2
)

#financial status
conditions=[
    df["health_score"] >= 30,
    df["health_score"] >= 20,
    df["health_score"] < 30,
]

choices= ["excellent", "stable", "risky"]

df["status"]= np.select(conditions, choices)

#rank momment by health 

df["rank"] = df["health_score"].rank(ascending=False)
print(df.sort_values)

#predict ssaving for next month
avg_growth = np.mean(np.diff(df["savings"]))
predicted_savings = df["savings"].df.iloc(-1) + avg_growth
print("predicted saving for next month is:", predicted_savings)

#visualitions
#income vs  expense
plt.figure(figsize=(10,5))
plt.plot(df["month"], df["income"], label="income", marker="o")
plt.plot(df["month"], df["total_expense"], label="expense", marker="s")
plt.title("income vs expense trennd")
plt.xlabel("month")
plt.ylabel("amount")
plt.legend()
plt.show()

#saving rate

plt.figure(figsize=(10,5))
plt.bar(df["month"], df["saving_rate%"])
plt.title("Monthly Savings Rate (%)")
plt.xlabel("Month")
plt.ylabel("%")
plt.show()

df.to_csv("advance finace analysis", index=False)
print("finance analysis saved")


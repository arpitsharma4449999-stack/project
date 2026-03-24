#=========PROJECT GOAL================
#to make a workout calculator using numpy pandas matplotlib

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = {
   "day":["mon", "tue", "wed", "thu", "fri", "sat"],
   "workout":["chest", "back", "legs","shoulder","arms","cardio"],
   "duration":[60,55,70,50,45,40],
   "calories":[450,420,520,400,380,300],
   "weight1_kg":[72,71.8,71.5,71.2,71,70.8],
   "Week2_kg": [71.6, 71.4, 71.1, 70.9, 70.6, 70.3],
   "steps":[8000,7000,6000,5000,6800,10000]

}

df = pd.DataFrame(data)
print(df)

#weekly summary

total_calories = np.sum(df["calories"])
avg_duration = np.mean(df["duration"])
weight_loss = np.round(df["weight_kg"].iloc[0] -  df["weight_kg"].iloc[1])

print("total calories burnt in a week:", total_calories)
print("average duration of workout is:", avg_duration)
print("weight  loss done in a week is:", weight_loss)

#bmi

height = 1.72
current_weight = df["weight_kg"].iloc[-1]

bmi = current_weight / (height**2)
print("your BMI:", round(bmi, 2) )

#hardest workoout day

hardest_workout = df.loc[df["calories"].idxmax()]
print("hardest workout day:\n", hardest_workout)

#heavy workout day

heavy_days = df.loc[df["calories"] > 400]
print("High Intensity Days:\n", heavy_days)

#save data to csv

df.to_csv("gym_progress.csv", index=False)
print("data saved to gym_progress.csv")

#visualitions
plt.figure(figsize=(8,5))
plt.plot(df["day"], df["calories"], marker='o')
plt.title("calories burnt in a week")
plt.xlabel("day")
plt.ylabel("calories")
plt.grid()
plt.show()

plt.figure(figsize=(8,5))
plt.bar(df["day"], df["duration"])
plt.title("workout duration")
plt.xlabel("day")
plt.ylabel("minutes")
plt.grid()
plt.show()

plt.figure(figsize=(8,5))
plt.plot(df["day"], df["weight_kg"], marker='o')
plt.title("weight progress")
plt.xlabel("day")
plt.ylabel("weight")
plt.grid()
plt.show()

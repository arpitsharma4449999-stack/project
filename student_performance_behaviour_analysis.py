#___________PROJECT GOAL______________
#TO CREATE A PROGRAM TO ANALYSE STUDENT PERFORMANCE AND BEHAVIOUR

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students_extended.csv")

#average
df["Average"]= df[["Math","Science","English"]].mean(axis=1)

#performance category
def performance(avg):
    if avg >= 80:
        return "Excellent"
    elif avg >= 60:
        return "Good"
    elif avg >= 40:
        return "Average"
    else:
        return 'Weak'
    
df["Performance"] = df["Average"].apply(performance)

#top and bottom students
top3 = df.sort_values(by="Average", ascending=False).head(3)
bottom3 = df.sort_values(by="Average").head(3)

print("\nTop 3 Students:")
print(top3[["Name","Average","Performance"]])

print("\nBottom 3 Students:")
print(bottom3[["Name","Average","Performance"]])

#correlations
print("StudyHours vs Marks:", df["StudyHours"].corr(df["Average"]))
print("SleepHours vs Marks:", df["SleepHours"].corr(df["Average"]))
print("ScreenTime vs Marks:", df["ScreenTime"].corr(df["Average"]))

#at risk students
at_risk = df[
    (df["Attendance"] < 65) &
    (df["Average"] < 50) &
    (df["ScreenTime"] > 5)
]

print("\nAt-Risk Students:")
print(at_risk[["Name","Attendance","ScreenTime","Average"]])

# Visualization
plt.scatter(df["ScreenTime"], df["Average"])
plt.xlabel("Screen Time (hrs)")
plt.ylabel("Average Marks")
plt.title("Screen Time vs Performance")
plt.show()


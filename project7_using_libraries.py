#=============PROJECT GOAL=============
#TO MAKE A PROJECT USING LIBRARIES(NUMPY,PANDAS,MATPLOT) RELATED TO STUDENT DATA

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv")
print("\n Orginal data")
print(df)

#calculations
df["total"]=df[["Maths","Science","English"]].sum(axis=1)
df["percentage"]=df["total"]/3

#grade
condition =[
    df["percentage"]>=85,
    df["percentage"]>=70,
    df["percentage"]>=50,
]
grade = ["A","B","C"]

df["grade"]=np.select(condition,grade,default="fail")

#rank
df["rank"]=df["total"].rank(ascending=False).astype(int)

print("\n updated data is  analysis:\n")
print(df)

#subject wise analysis
subjects =["Maths", "Science", "English"]
subject_avg =df[subjects].mean()
subject_max =df[subjects].max()

print("\n📊 Subject-wise Average Marks:")
print(subject_avg)

#topper
topper=df.loc[df["total"].idxmax()]
print("\n🏆 Topper Student:" )
print([["toppers student","total","percentage"]])

#visulitions
#bar chart : total marks
plt.figure()
plt.plot(df["Student"],df["total"])
plt.xlabel("students")
plt.ylabel("total")
plt.title("total marks comparision")
plt.grid()
plt.show()


#line chart:percentage
plt.figure()
plt.plot(df["Student"],df["percentage"],marker='o')
plt.xlabel("students")
plt.ylabel("percentage")
plt.title("student percentage comparsion")
plt.grid()
plt.show()


# Bar chart: Subject-wise average
plt.figure()
plt.plot(subject_avg.index, subject_avg.values)
plt.xlabel("subjects")
plt.ylabel("average marks")
plt.title("subject wise average marks")
plt.grid()
plt.show()




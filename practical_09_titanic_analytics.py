!pip install pandas matplotlib

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("/content/Titanic-Dataset.csv")
print(df)

#Display First 5 Records
print(df.head())

#Understand the Dataset
print(df.shape)

#Display column names
print(df.columns)

#Display data types
print(df.dtypes)

#Dataset information
df.info()

#First 10 records
print(df.head(10))

#Last 5 records
print(df.tail())

#Random records
print(df.sample(5))

#Statistical Analysis
print(df.describe())

# Age statistics
print(df["Age"].describe())

#Checking missing value
print(df.isnull().sum())

#Handling Missing values
df["Age"]=df["Age"].fillna(df["Age"].mean())
# Replace missing Embarked values with the mode
df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)
#check again:
print(df.isnull().sum())

print("Age column:")
print(df["Age"])

print("\nName, Age, Sex and Survived columns:")
print(df[["Name", "Age", "Sex", "Survived"]])

# Passengers older than 50
old_passengers = df[df["Age"] > 50]
print("Passengers older than 50:")
print(old_passengers)

# Female passengers
female = df[df["Sex"] == "female"]
print("Female passengers:")
print(female)

# First-class passengers
first_class = df[df["Pclass"] == 1]
print("First class passengers:")
print(first_class)

print("Survival rate according to gender:")
print(df.groupby("Sex")["Survived"].mean())

print("Survival rate according to passenger class:")
print(df.groupby("Pclass")["Survived"].mean())

print("Number of passengers in each class:")
print(df["Pclass"].value_counts())

print("Number of passengers by gender:")
print(df["Sex"].value_counts())

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 18, 35, 60, 100],
    labels=["Child", "Young Adult", "Adult", "Senior"]
)
print(df[["Age", "Age_Group"]].head(10))
print("Survival rate by age group:")
print(df.groupby("Age_Group", observed=True)["Survived"].mean())

df["Sex"].value_counts().plot(kind="bar")
plt.title("Number of Passengers by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Passengers")
plt.show()

df["Survived"].value_counts().plot(kind="bar")
plt.title("Passenger Survival Count")
plt.xlabel("Survival Status (0 = Did Not Survive, 1 = Survived)")
plt.ylabel("Number of Passengers")
plt.show()

survival_gender = pd.crosstab(
    df["Sex"],
    df["Survived"]
)
print(survival_gender)
survival_gender.plot(kind="bar")
plt.title("Survival by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Passengers")
plt.show()

survival_class = pd.crosstab(
    df["Pclass"],
    df["Survived"]
)
print(survival_class)
survival_class.plot(kind="bar")
plt.title("Survival by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")
plt.show()

plt.hist(df["Age"].dropna(), bins=20)
plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

plt.scatter(df["Age"], df["Fare"])
plt.title("Age vs Fare")
plt.xlabel("Age")
plt.ylabel("Fare")
plt.show()

numeric_data = df[
    ["Survived", "Pclass", "Age", "SibSp", "Parch", "Fare"]
]
print(numeric_data.corr())

# Q1). Average age of passengers
print("Average age:", df["Age"].mean())

# Q2). Number of male and female passengers
print("Passengers by gender:")
print(df["Sex"].value_counts())

# Q3). Percentage of passengers who survived
print("Survival percentage:", df["Survived"].mean() * 100)

# Q4). Average fare
print("Average fare:", df["Fare"].mean())

# Q5). Survival rate by passenger class
print("Survival rate by passenger class:")
print(df.groupby("Pclass")["Survived"].mean())

# Q6). Survival rate by gender
print("Survival rate by gender:")
print(df.groupby("Sex")["Survived"].mean())

# PRACTICAL 7: PANDAS DATAFRAME
# Objective:
# Import a CSV file into a Pandas DataFrame and perform data inspection,
# selection, deletion, missing-value handling, sorting, merging,
# applying functions and data visualization.
#
# In Google Colab, install the libraries in a separate cell if required:
# !pip install pandas matplotlib

import pandas as pd
import pandas
import matplotlib.pyplot as plt
from IPython.display import display


# ---------------------------------------------------------
# PART 1: PANDAS VERSION
# ---------------------------------------------------------

print("Pandas version:")
print(pandas.__version__)


# ---------------------------------------------------------
# PART 2: LOAD CANCER DATASET
# ---------------------------------------------------------

# Mount Google Drive before loading the dataset.
# If Cancer_Data.csv is already uploaded to /content, this mount is optional.
from google.colab import drive
drive.mount('/content/drive')

# Loading data into a DataFrame
data_frame = pd.read_csv('/content/Cancer_Data.csv')


# ---------------------------------------------------------
# PART 3: VIEWING AND UNDERSTANDING DATAFRAME
# ---------------------------------------------------------

# Displaying first ten rows
print("\nFirst 10 rows:")
display(data_frame.head(10))

# Displaying last ten rows
print("\nLast 10 rows:")
display(data_frame.tail(10))

# Program to print all the column names of the DataFrame
print("\nColumn names:")
print(list(data_frame.columns))

# Determine shape, index and column details
print("\nShape of DataFrame:")
print(data_frame.shape)

print("\nIndex of DataFrame:")
print(data_frame.index)

print("\nColumns of DataFrame:")
print(data_frame.columns)

# Display data types
print("\nData types:")
print(data_frame.dtypes)

# Summary of DataFrame
print("\nDataFrame information:")
data_frame.info()


# ---------------------------------------------------------
# PART 4: STATISTICAL SUMMARY
# ---------------------------------------------------------

# Calculate count, mean, std, min, and max as well as quartiles.
print("\nStatistical summary:")
display(data_frame.describe())

# Statistical summary of numerical columns
print("\nStatistical summary of numerical columns:")
display(data_frame.describe(include='number'))

# Statistical summary of categorical columns
print("\nStatistical summary of categorical columns:")
display(data_frame.describe(include='object'))


# ---------------------------------------------------------
# PART 5: MISSING VALUE HANDLING
# ---------------------------------------------------------

print("\nMissing values in the dataset:")
display(data_frame.isnull())

# Find the number of missing values in the dataset
print("\nNumber of missing values in each column:")
print(data_frame.isnull().sum())

# Display columns that contain missing values
missing_values = data_frame.isnull().sum()
print("\nColumns that contain missing values:")
print(missing_values[missing_values > 0])

# Removing rows containing missing values
# Store the result separately so the original DataFrame is retained.
data_frame_without_missing = data_frame.dropna()
print("\nDataFrame after removing rows with missing values:")
display(data_frame_without_missing.head())

# Fill all missing values with 1
data_frame_filled_with_one = data_frame.fillna(1)
print("\nMissing values filled with 1:")
print(data_frame_filled_with_one.isnull().sum())

# Fill missing values in the texture_mean column
col = "texture_mean"
value = 0
data_frame[col] = data_frame[col].fillna(value)

# Another way to fill missing values in texture_mean
# data_frame["texture_mean"] = data_frame["texture_mean"].fillna(0)

# Check the number of missing values after filling
print("\nMissing values after filling texture_mean:")
print(data_frame.isnull().sum())


# ---------------------------------------------------------
# PART 6: DELETING AND RENAMING ROWS
# ---------------------------------------------------------

# Remove the 5th row (position 4)
data_frame = data_frame.drop(data_frame.index[4])
print("\nDataFrame after removing the 5th row:")
display(data_frame.head())

# Renaming rows
# Assign the result back to data_frame so the index labels are changed.
data_frame = data_frame.rename(index={
    0: "First",
    1: "Second"
})

print("\nDataFrame after renaming rows:")
display(data_frame.head())


# ---------------------------------------------------------
# PART 7: ADDING A NEW COLUMN
# ---------------------------------------------------------

# Creates a new column with all values equal to 1
data_frame['NewColumn'] = 1

# Display first five rows
print("\nDataFrame after adding NewColumn:")
display(data_frame.head())


# ---------------------------------------------------------
# PART 8: SORTING DATA
# ---------------------------------------------------------

# Sort by radius_mean in descending order
result = data_frame.sort_values(
    by='radius_mean',
    ascending=False
).head()

# Display result
print("\nTop records sorted by radius_mean:")
display(result)

# Display top 5 records as per radius_mean
result = data_frame.sort_values(
    by='radius_mean',
    ascending=False
).head()

print("\nSelected columns from top 5 records:")
display(
    result[
        ['id', 'diagnosis', 'texture_mean', 'radius_mean', 'area_mean']
    ]
)

# Sort DataFrame by area_mean in descending order
print("\nTop 10 records sorted by area_mean:")
display(
    data_frame.sort_values(
        by=['area_mean'],
        ascending=False
    ).head(10)
)

# Sort by area_mean and then by radius_mean
# Highest area_mean first
# If area_mean is the same, highest radius_mean first
print("\nSort by area_mean and radius_mean:")
display(
    data_frame.sort_values(
        by=['area_mean', 'radius_mean'],
        ascending=[False, False]
    ).head(10)
)


# ---------------------------------------------------------
# PART 9: MERGING TWO DATAFRAMES
# ---------------------------------------------------------

# Creating DataFrame 1
df1 = pd.DataFrame({
    'id': [842302, 842517, 84300903, 84348301],
    'Radius': [17.99, 20.57, 19.69, 11.42],
    'Texture': [10.38, 17.77, 21.25, 20.38]
})

# Display DataFrame 1
print("\nDataFrame 1:")
display(df1)

# Creating DataFrame 2
df2 = pd.DataFrame({
    'id': [842302, 842517, 84300903, 84348301],
    'Diagnosis': ['M', 'M', 'M', 'M']
})

# Display DataFrame 2
print("\nDataFrame 2:")
display(df2)

# Merging two DataFrames
df = pd.merge(df1, df2)

# Display merged DataFrame
print("\nMerged DataFrame:")
display(df)


# ---------------------------------------------------------
# PART 10: APPLYING A FUNCTION
# ---------------------------------------------------------

# Create a function to find Diagnosis
def get_diagnosis(patient_id):
    return df2.loc[
        df2['id'] == patient_id,
        'Diagnosis'
    ].values[0]


# Apply function to df1
df1['Diagnosis'] = df1['id'].apply(get_diagnosis)

# Display updated DataFrame
print("\nDataFrame after applying function:")
display(df1)


# ---------------------------------------------------------
# PART 11: ASSIGNMENT DATAFRAME EXAMPLES
# The following examples are from the Practical 7 handout.
# ---------------------------------------------------------

# Step 1: Import Pandas and Create DataFrame
data = {
    "Name": ["Amit", "Priya", "Rahul", "Sneha", "Karan"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 92, 67, 78, 55],
    "Department": ["AI&DS", "CSE", "AI&DS", "CSE", "AI&DS"]
}

df = pd.DataFrame(data)

print("\nStudent DataFrame:")
display(df)


# 1. head() – Display First Rows
print("\nFirst 3 records:")
display(df.head(3))


# 2. tail() – Display Last Rows
print("\nLast 2 records:")
display(df.tail(2))


# 3. info() – Display DataFrame Information
print("\nStudent DataFrame information:")
df.info()


# 4. describe() – Statistical Summary
print("\nStudent statistical summary:")
display(df.describe())


# 5. loc[] – Label-Based Selection
print("\nLabel-based selection:")
display(df.loc[0:2, ["Name", "Marks"]])

# Filter students with marks greater than 70
print("\nStudents with marks greater than 70:")
display(df.loc[df["Marks"] > 70, ["Name", "Marks"]])


# 6. iloc[] – Position-Based Selection
print("\nPosition-based selection:")
display(df.iloc[0:3, 0:3])


# 7. sort_values() – Sort Data
print("\nStudents sorted by marks in descending order:")
display(df.sort_values("Marks", ascending=False))


# 8. groupby() – Group and Analyze Data
print("\nAverage marks by department:")
display(df.groupby("Department")["Marks"].mean())

print("\nTotal marks by department:")
display(df.groupby("Department")["Marks"].sum())

print("\nMaximum marks by department:")
display(df.groupby("Department")["Marks"].max())

print("\nMinimum marks by department:")
display(df.groupby("Department")["Marks"].min())


# 9. fillna() – Handle Missing Values
# First create a DataFrame containing missing data.
df2 = df.copy()
df2.loc[2, "Marks"] = None

print("\nStudent DataFrame with missing marks:")
display(df2)

# Replace the missing value with the mean.
df2["Marks"] = df2["Marks"].fillna(df2["Marks"].mean())

print("\nMissing marks replaced with mean:")
display(df2)


# 10. drop() – Remove Rows or Columns

# Remove a column
print("\nDataFrame after removing Age column:")
display(df.drop("Age", axis=1))

# Remove a row
print("\nDataFrame after removing row with index 2:")
display(df.drop(2, axis=0))


# ---------------------------------------------------------
# PART 12: DATA VISUALIZATION USING PANDAS
# The assignment demonstrates line, bar and box plots.
# ---------------------------------------------------------

# Line plot
print("\nLine plot:")
data_frame[['radius_mean', 'texture_mean']].plot.line()
plt.title("Radius Mean and Texture Mean")
plt.xlabel("Index")
plt.ylabel("Value")
plt.show()

# Bar plot
print("\nBar plot:")
data_frame['diagnosis'].value_counts().plot.bar()
plt.title("Diagnosis Count")
plt.xlabel("Diagnosis")
plt.ylabel("Count")
plt.show()

# Box plot
print("\nBox plot:")
data_frame.boxplot(column='area_mean', by='diagnosis')
plt.title("Area Mean by Diagnosis")
plt.suptitle("")
plt.xlabel("Diagnosis")
plt.ylabel("Area Mean")
plt.show()

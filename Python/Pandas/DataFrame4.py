# Handling missing values and duplicate data

import pandas as pd 

data = {
    "Name" : ["Rohan","Harshita","Tanya","Chitra","Chitra"],
    "Marks" : [78,65,None,85,85],
    "Attendance":[72,56,42,None,None]
}

df = pd.DataFrame(data)
print(df)

# Identify missing value 
print(df.isnull())

# Count missing values column-wise 
print(df.isnull().sum())

# Remove record containing missing value 
clean_df = df.dropna()
print(clean_df)

# Fill missing values (mean)
df["Marks"] = df['Marks'].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
print(df)

# Identify duplicate records 
print(df.duplicated())

# Remove duplicate records
print(df.drop_duplicates())
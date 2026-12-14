import pandas as pd

data = {
    "Stu_name" : ["Om","Ram","Raj","Krish"],
    "Python" : [89,95,82,93],
    "DSA" : [78,85,79,89],
    "NIT" : [95,91,97,89],
    "ADBMS" : [81,85,92,88]
}

df = pd.DataFrame(data)

# adding one or more column to DataFrame

df["Total"] = df["Python"] + df["DSA"] + df["NIT"] + df["ADBMS"]
print(df)

# Rename column 
df = df.rename(columns={"NIT":"NTIM"})
print(df)


# Average Column
df["Average"]=df[["Python","DSA","ADBMS","NTIM"]].mean(axis=1)
print(df)

# Delete column
df.drop(columns={"Average"},inplace=True)
print(df)

import pandas as pd

data = {
    "Stu_name" : ["Om","Ram","Raj","Krish"],
    "Python" : [89,95,82,93],
    "DSA" : [78,85,79,89],
    "NIT" : [95,91,97,89],
    "ADBMS" : [81,85,92,88]
}

df = pd.DataFrame(data)

# Selecting columns

print(df["Stu_name"])   #single column

print(df[["Stu_name","Python"]])  #multiple columns as list

# Selecting rows

print("Python marks :- ",df.loc[0,"Python"])    #Python marks with index


print(df.loc[1:3])      #Selecting rows 3 rows from 1st row


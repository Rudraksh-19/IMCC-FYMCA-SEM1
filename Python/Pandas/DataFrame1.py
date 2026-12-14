import pandas as pd

data = {
    "Stu_name" : ["Om","Ram","Raj","Krish"],
    "Python" : [89,95,82,93],
    "DSA" : [78,85,79,89],
    "NIT" : [95,91,97,89],
    "ADBMS" : [81,85,92,88]
}

df = pd.DataFrame(data)

print(df)


# DataFrame properties

print("Size :- ",df.shape)
print("Columns :- ",df.columns)
print("Index :- ",df.index)
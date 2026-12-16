
# Combining Datasets - concatanate and search 

import pandas as pd

#Concanating dataframes

group1 = pd.DataFrame({
    "Name" : [",Swara", "Bharat"],
    "Marks" : [85,78]
})

group2 = pd.DataFrame({
    "Name" : [",Charu", "Dev"],
    "Marks" : [65,95]
})

combined=pd.concat(
    [group1,group2],
    ignore_index=True
)
print(combined)

# Merging two dataframes 
student=pd.DataFrame({
    "Rno":[101,102,103],
    "Name" : ["Ashish","Charu","Dev"]
})
marks = pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[78,65,85],
    "DSA":[87,84,85],
    "ADBMS":[85,86,87],
    "NT":[74,65,89]
})
result=pd.merge(
    student,
    marks,
    on="Rno"
)
print(result)

# Inner join
r1=pd.merge(student,marks,on="Rno",how="inner")
print(r1)

# Left Join
r2 = pd.merge(student,marks,on="Rno",how="left")
print(r2)

# Outer Join
r3 = pd.merge(student,marks,on="Rno",how="outer")
print(r3)
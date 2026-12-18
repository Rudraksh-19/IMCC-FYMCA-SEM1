# Student Performance Analysis

import numpy as np
import matplotlib.pyplot as plt

#Student Names 

#Marks 
marks = np.array([
    [75,78,79,82],
    [89,35,78,64],
    [67,87,92,32],
    [56,75,67,89],
    [87,98,91,88]
])

subjects = ["Pyton", "DSA", "ADBMS", "NT"]
print(marks)
print(subjects)


# Calculate subject wise average
sub_avg = marks.mean(axis=0)

#Calculate student wise average
std_avg = marks.mean(axis=1)

print("Subject wise average : ", sub_avg)
print("Student wise average : ", std_avg)

#Scatter plot-Student performance
plt.scatter(
    sub_avg,
    sub_avg[:5],
    color="orange",
    s=100
)
plt.title("Scatter plot demonstration")
plt.xlabel("Subject average")
plt.ylabel("Student average")

plt.grid(True)
plt.show()

# Histogram
all_marks = marks.flatten()    #multidimensional arrys -> 1d array
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)
plt.title("Distrubution of Students")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()


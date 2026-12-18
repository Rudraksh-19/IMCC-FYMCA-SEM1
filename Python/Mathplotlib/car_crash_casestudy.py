import numpy as np
import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt 

# Load dataset 
crashes = sns.load_dataset("car_crashes")
crashes.head()

# 1 Create a NumPy array of total crashes from the dataset. (2 M)
total_crashes_np = crashes['total'].to_numpy()
print(" Numpy Array of Total Crashes (first 5 values) :- ")
print(total_crashes_np[:5])

# 2 Create a Series for alcohol-related crashes (alcohol). (5 M)
alcohol_series = pd.Series(crashes['alcohol'])
print("Alcohol Series (first 5 values) : ")
print(alcohol_series.head()) 

# 3 Check for missing values and fill missing entries in not_distracted using the
#column mean. (5 M)

missing_not_distracted = crashes['not_distracted'].isna().sum()
mean_not_distracted = crashes['not_distracted'].mean()

crashes['not_distracted'] = crashes['not_distracted'].fillna(mean_not_distracted)

print("3. Missing values in 'not_distracted' : ", missing_not_distracted)
print("Filled missing values with mean : ", mean_not_distracted)

# 4 Select all rows where speeding rate is greater than median. (5 M)
median_speeding = crashes['speeding'].median()
high_speeding = crashes[crashes['speeding'] > median_speeding]
print("4. Rows where speeding > median (first 5 rows) : ")
print(high_speeding.head())

# 5 Plot a scatter plot of alcohol vs speeding. (8 M)
plt.figure(figsize=(8,6))
plt.scatter(crashes['alcohol'], crashes['speeding'])
plt.xlabel('Alcohol')
plt.ylabel('Speeding')
plt.title('Scatter Plot : Alcohol vs Speeding')
plt.grid(True)
plt.show()

# 6 Plot a bar plot of alcohol vs speeding. (8 M)
plt.figure(figsize=(8,6))
plt.bar(crashes['alcohol'], crashes['speeding'])
plt.xlabel('Alcohol')
plt.ylabel('Speeding')
plt.title('Scatter Plot : Alcohol vs Speeding')
plt.grid(True)
plt.show()


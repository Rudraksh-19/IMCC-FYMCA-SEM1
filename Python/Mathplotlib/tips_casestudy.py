# Tips case study

# Import required libraries 
import numpy as np 
import seaborn as sns
import matplotlib.pyplot as plt

#load the tips dataset 
tips = sns.load_dataset('tips')

#1 extract total_bill and tiop as numpy array 
total_bill_np = tips['total_bill'].to_numpy()
tip_np = tips['tip'].to_numpy()

print("Total bill as array : ",total_bill_np)
print("Total tip as array : ",tip_np)

#2 Detect missing values in tip and total_bill. (5 M)
missing_total_bill = tips['total_bill'].isna().sum()
missing_tip = tips['tip'].isna().sum()

print("Missing total_bill values: ",missing_total_bill)
print("Missing tip values : ",missing_tip)

# 3 Fill missing tip with the median. (5 M)
median_tip =tips['tip'].median()
tips['tip'] = tips['tip'].fillna(median_tip)

print("Median tip : ", median_tip)
print("Missing tip values after filling : ",tips['tip'].isna())

# 4 Rank customers by tip percentage. (5 M)
tips['tip_percent'] = (tips['tip'] / tips['total_bill']) * 100 
tips['tip_rank'] = tips['tip_percent'].rank(ascending=False)

print("\nTop 5 ranked customers by tip percentage : ")
print(tips[['total_bill','tip','tip_percent','tip_rank']].head())

# 5 Scatter plot: total bill vs tip. (8 M)

plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'], tips['tip'])
plt.xlabel('Total Bill ($)')
plt.title('Scatter Plot : Total Bill vs Tip')
plt.grid(True)
plt.show()




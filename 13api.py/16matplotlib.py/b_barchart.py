import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
"""
labels=["A","B","C"]
values=[1,4,2]
bars=plt.bar(labels, values)
bars[0].set_hatch("/")
plt.figure(figsize=(6,4))
plt.show()
"""

#USING CSV FILE
sales = pd.read_csv("sales.csv")
print(sales)

#creating line graph
plt.plot(sales["Month"],sales["Sales"],marker="o")
plt.plot(sales["Month"], sales["Expenses"])
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()

plt.xticks(rotation=45)#rotate Month name so that they are easy to read
plt.show()


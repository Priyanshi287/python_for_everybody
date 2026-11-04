#A histogram in Matplotlib is used to show the distribution of numerical data. It helps you understand how frequently values fall within different ranges.
#bins=5 → divides the data into 5 intervals (groups)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
bins=[5000,10000,15000,20000]
sales = pd.read_csv("sales.csv")
plt.hist(sales.Expenses, bins=bins, color='#4287f5') #you can select the colour code by searching color picker on google
plt.show()

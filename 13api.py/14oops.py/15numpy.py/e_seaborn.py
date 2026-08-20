#Seaborn is a library that uses Matplotlib underneath to plot graphs. It will be used to visualize random distributions.
#Displot stands for distribution plot, it takes as input an array and plots a curve corresponding to the distribution of points in the array.
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot([0,1,2,3,4,5])
plt.show()
#output of above
"""Range 1 → 0 to 1.25
Range 2 → 1.25 to 2.5
Range 3 → 2.5 to 3.75
Range 4 → 3.75 to 5

Range/bins 1: 0, 1       → Count = 2
Range 2: 2          → Count = 1
Range 3: 3          → Count = 1
Range 4: 4, 5       → Count = 2

"""
sns.displot([0,1,2,3,4,5], kind="kde") #kde is kernel density estimate that is used to give curves instead of bars in graph
plt.show()

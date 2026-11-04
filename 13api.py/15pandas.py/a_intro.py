#pandas are used for tables/datasets(rows and cols). use for excel spreadsheet and csv files
#numpy is to perform numerical operations
#kaggle learn 
import pandas as pd
#two core objects in pandas: the DataFrame(table) and the Series(list).
#row label starts from 0 by default 
print(pd.DataFrame({'Yes':[50,21], 'No':[131,21]}))
#giving row label(index)
print(pd.DataFrame({'apple':[10,15], 'mango':[12,30]}, index=["day1", "day2"]))


#series- a single column of a DataFrame
print(pd.Series([1,2,3,4]))
#assigning index
print(pd.Series([1,2,3], index=["2015","2016","2017"]))

#CSV file is a table of values separated by commas. Hence the name: "Comma-Separated Values", or CSV.
#pd.read_csv() 
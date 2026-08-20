import numpy as np
#Create a filter array that will return only even elements from the original array:
arr=np.array([1,2,3,4,5,6,7])
filter_arr=arr%2==0
newarr=arr[filter_arr]
print(filter_arr)
print(newarr)
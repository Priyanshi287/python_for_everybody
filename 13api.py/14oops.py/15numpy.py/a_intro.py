#NumPy is a Python library used for working with arrays.
#Why is NumPy Faster Than Lists?-NumPy arrays are stored at one continuous place in memory unlike lists, so processes can access and manipulate them very efficiently.
import numpy as np
arr=np.array([1,2,3,4,5])
print(arr)
print(arr.ndim) #to get the dimension
print(arr.shape)#to get rows and col
print(arr.dtype) #for data type
print(arr.itemsize)#get size
print(arr.nbytes)#get total bytes
print(type(arr))

#ACCESSING/ CHANGING SPECIFIC ELEMENTS, ROWS, COLUMNS
a=np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
print(a)
print(a.ndim)
print(a.shape)
print(a[1,5])
print(a[1,-2])
print (a[0,:])
print(a[:,2])
print(a[0, 1:6:2]) #[startindex:endindex:stepsize]
print(a[0, 1:6:-2])
a[1,5]=20
print(a)#changing the element 

#3D ARRAY
b=np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print(b[0,1,2])
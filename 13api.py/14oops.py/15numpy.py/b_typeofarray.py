#INITIALISING DIFFERENT TYPES OF ARRAYS
import numpy as np

print(np.zeros((2,3)))#ALL 0'S matrix 
print(np.ones((4,2,2),dtype='int32')) #all 1's matrix [remove dtype and see by default it will take float instead of int ]
print(np.full((2,2),99)) #2*2 matrix with 99 as no
print(np.random.rand(4,2)) #random no matrix
print(np.random.randint(-4,9,size=(3,3)))#int no
print(np.identity(5))

#repeat an array
arr=np.array([[1,2,3]])
r1=np.repeat(arr, 3, axis=0)
print(r1)

arr=np.array([1,2,3,4,4,6,7,8,9,10,11,12])
newarr=arr.reshape(4,3) #this means that it will create 4 array having 3 elements each
print(newarr)
print(np.array_split(arr,3))
print(np.where(arr==4))
print(np.sort(arr))#for sorting the array

#flattening the arrays
x=np.array([[1,2,3],[4,5,6]])
newx=arr.reshape(-1)
print(newx)
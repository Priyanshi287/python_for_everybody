import numpy as np
a=np.array([1,2,3,4])
print(a-2)
print(np.cos(a))
x=a.copy()#making a new copy of the array
print(x)
y=a.view()#viewing the original array
print(y)


# randint() method takes a size parameter where you can specify the shape of an array
from numpy import random 
x=random.randint(100, size=(5))
x = random.randint(100, size=(3, 5)) # 3 row containg 5 random integer
x = random.choice([3, 5, 7, 9], size=(3, 5))
print(x)

#random permutation of elements- use shuffle()-makes changes in the original array and permutation() keyword
arr=np.array([1,2,3,4,5])
random.shuffle(arr)
print(arr)
print(random.permutation(arr))

#convert degree to radians 
arr1=np.array([90,180,270,360])
print(np.deg2rad(arr1))
print(np.rad2deg(arr1))
print(np.sin(np.pi/2))

base=3
perp=4
print(np.hypot(base, perp))

p=np.array([1,1,1,2,3,4,5,5,6,2])
print(np.unique(p))

x1=np.array([1,2,3])
x2=np.array([3,4,5,6])
print(np.union1d(x1,x2))
print(np.intersect1d(x1,x2,assume_unique=True))
print(np.setdiff1d(x1,x2,assume_unique=True))
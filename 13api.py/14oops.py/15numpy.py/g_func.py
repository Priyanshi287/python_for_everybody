#add func
import numpy as np
x=[1,2,3,4,5]
y=[4,5,6,7,8]
z=np.add(x,y)
print(z)

#creating the func=> use frompyfunc()-> func name, i/p, o/p
def myadd(x,y):
    return x+y
myadd=np.frompyfunc(myadd,2,1)#user can give 2 input to get one output
print(myadd([1,2,3,4],[5,6,7,8]))

arr1=np.array([10,11,12])
arr2=np.array([2,3,4])
print(np.add(arr1, arr2))
print(np.subtract(arr1,arr2))
print(np.multiply(arr1,arr2))
print(np.divide(arr1,arr2))
print(np.power(arr1,arr2))
print(np.mod(arr1,arr2))#mod is to get the remainder
print(np.divmod(arr1,arr2))#returns quotient and mod

a=np.array([-1,-2,1,3,-4])
print(np.absolute(a)) #makes -ve to +ve

#ROUNDING DECIMALS
#trunc()/ fix()- trunc is truncation - remove the digits after decimals
print(np.trunc([-3.33, 3.66]))
print(np.fix([-3.33, 3.66]))
#the around() function increments preceding digit or decimal by 1 if >=5 else do nothing.
print(np.around(3.166,2))
print(np.ceil([-3.1666,3.6667]))#The ceil() function rounds off decimal to nearest upper integer.
print(np.floor([-3.1666, 3.6667]))#The floor() function rounds off decimal to nearest lower integer.


#taking log
x=np.arrange(1,10)#arange(1, 10) function returns an array with integers starting from 1 (included) to 10 (not included).
print(np.log10(x)) #base as 10
print(np.log(x))

#summation -add of n elements- use sum
#add- happens btw 2 elements
a1=np.array([1,2,3])
a2=np.array([1,3,5])
print(np.sum([a1,a2]))
print(np.sum([a1,a2], axis=1))#axis=1, NumPy will sum the numbers in each array.
print(np.cumsum(a1))#cummulative summation-partially adding the elements in array. The partial sum of [1, 2, 3, 4] would be [1, 1+2, 1+2+3, 1+2+3+4] = [1, 3, 6, 10].
print(np.prod(a1))#for product
print(np.prod([a1,a2], axis=1))
print(np.prod([a1,a2]))
print(np.cumprod(a1))
print(np.diff(a1))
print(np.diff(a1,n=2))#means doing the diff 2 times 


num1=4
num2=6
print(np.lcm(num1, num2))
print(np.gcd(num1, num2))

#reduce()- it is used to take the lcm of whole array
arr=np.arrange(1,11)
print(np.lcm.reduce(arr))
print(np.gcd.reduce(arr))

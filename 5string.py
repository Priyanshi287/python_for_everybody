#len is used to calculate length of a string
#index starts from 0
"""
fruit="banana"
index=0
while index<len(fruit):
    letter=fruit[index]
    print(index,letter)
    index=index+1
"""
#operation on string
#slicing- uses sqaure brackets; gives range of characters
#[start:end]; but end is not included
"""
b = "Hello, World!"
print(b[2:5])
print(b[:5])
print(b[2:])
print(b[:])
print(b[-5:-2])#starts from last

#concatenation(+)
a = "Hello"
b = "World"
c = a + " " + b 
print(c)
"""

#in operator To check if a certain phrase or character is present in a string
#fruit="apple"
#"p" in fruit

#upper and lower case
"""
a = "Hello, World!"
print(a.upper())
print(a.lower())
print(a.strip())
print(a.replace("H","J"))
"""

#searching in a string 
fruit="apple"
pos=fruit.find("pp")
print(pos)


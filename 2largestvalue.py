#largest value
"""
large=-1
num=[9,30,21,4,56,13]
for i in num:
    if i>large:
        large=i
print(large)
"""

#smallest value
"""
num=[9,30,4,2]
smallest=num[0]
for i in num:
    if i<smallest:
        smallest=i
print(smallest)
"""
#or
numbers = [9, 30, 21, 4, 56, 13]
smallest =None
for i in numbers:
    if smallest is None:
        smallest=i
    elif i<smallest:
        smallest =i
print(smallest)

smallest = None


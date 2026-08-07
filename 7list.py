#list is the collection of many values in a single variable
#use [] brackets; they are mutable

friends=["A","B","C"]
print(friends[1])
print(len(friends))
print(range(len(friends)))
#insert items
friends.insert(2,"f")
print(friends)
print(friends.append("d"))

#concatenation of list (+)
first=[1,2,3]
second=[4,5,6]
print(first+second)
first[1:]
first.append(11)
print(first)
11 in first #return true or false in and not in

fruits=["straw","mango","apple"]
fruits.sort()
print(fruits)
sort(reverse = True)


#split func
name="priyanshi soni"
print(name.split())

email="priyanshi@gmail.com"
print(email.split('@'))
pieces=email.split('@')
print(pieces[0])
print(pieces[1])

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[-4:-1])


thislist = ["apple", "banana", "cherry"]
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")

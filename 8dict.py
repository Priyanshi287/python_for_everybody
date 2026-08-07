car={"brand":"ford", "model":"mustang", "year":1964, "colors":["red","white","blue"]}
print(car)
car.update({"year":2020})
#accessing the element
x=car["model"] #or x=car.get("model")


y=car.keys()
z=car.values()
r=car.items()

#to get the count 
counts=dict()
names=["A","B","A","C","B"]
for name in names:
    counts[name]=counts.get(name,0)+1
print(counts)

#to count frequency of each word using dictionary
line=input("enter a line: ")
counts={}
for word in line.split():
    counts[word]=counts.get(word,0)+1
print(counts)

#to copy a dict
dict1={"name":"A", "class":"first", "marks":10}
dictcopy=dict1.copy() #or dictcopy=dict(dict1)
print(dictcopy)

#NESTED DICTIONARY
family={
    "child1":{"name":A, "year":2000},"child2":{"name":"b", "year":2005},
}

#tuples 
(0,1,2)<(5,1,2)#true #0<5 return true will not check further
("timtime")>("kuku") #return true as t>k ; wont check further now

d={'a':10, 'b':1,'c':22}
print(sorted(d.items()))

fhand=open("file.txt")
counts=dict()
for line in fhand:
    words=line.split()
    for word in words:
        counts[word]=counts.get(word, 0)+1;
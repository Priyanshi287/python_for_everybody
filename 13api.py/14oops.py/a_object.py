#class - it is a template
#attribute- variable within the c;ass
#method- func within a class
#obeject-instance of the class 
#constructoe- code that runs when the object is created
#inheritance- ability to extend new class

"""
class Myclass:
    x=5
p1=Myclass()
print(p1.x)"""
"""
# Create a class
class Person:
  def __init__(self, name, age): #def is to define a func ; __init__ is a special method in Python called the constructor
    self.name = name
    self.age = age

  def greet(self):
    print("Hello, my name is " + self.name)

# Create an object
p1 = Person("John", 36)

# Call the greet method
p1.greet()
 #without the __init__() method, you would need to set properties manually for each object:
class Person:
  pass

p1 = Person()
p1.name = "Tobias"
p1.age = 25

print(p1.name)
print(p1.age)

#multiple parameterclass Person:
  def __init__(self, name, age, city, country): #self refers to the current object of the class
    self.name = name
    self.age = age
    self.city = city
    self.country = country

p1 = Person("Linus", 30, "Oslo", "Norway")

print(p1.name)
print(p1.age)
print(p1.city)
print(p1.country)
"""

      

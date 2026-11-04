""""
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  pass#use pass keyword when you dont want to add any other property or method to the class

x = Student("Mike", "Olsen")
x.printname()
"""
"""
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  def __init__(self, fname, lname):
    Person.__init__(self, fname, lname) #__init__ overrides the func

x = Student("Mike", "Olsen")
x.printname()
"""

"""
#multiple inheritance
#super keyword
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  def __init__(self, fname, lname):
    super().__init__(fname, lname) #using the super() function, you do not have to use the name of the parent element, it will automatically inherit the methods and properties from its parent.



x = Student("Mike", "Olsen")
x.printname()
"""

# Create the Animal class
class Animal:
     def __init__(self,name):
        self.name=name
     def speak(self):
        print(self.name)
# Create the Dog class (inherits from Animal)
class Dog(Animal):
     pass
# Create an object
d1 = Dog("Rex")
# Call the speak method
d1.speak()




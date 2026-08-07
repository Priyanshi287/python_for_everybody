#Methods are functions that belong to a class
"""
class Person:
  def __init__(self, name):
    self.name=name
  def greet(self):#method greet
    return "Hello, "+self.name
  def welcome(self):#method welcome
    message =self.greet()
    print(message +"!Welcome to our website")
p1=Person("Tobias")
p1.welcome()
"""
# Create the Car class
class Car:

    def __init__(self, brand): #there should be no space in __init__ and () but should have space with def
        self.brand = brand

    def show(self):#show method
        print(self.brand)


# Create an object
c1 = Car("Ford")

# Call the show method
c1.show()
#deleting a method 
del Car.greet
c1.greet() #cause error
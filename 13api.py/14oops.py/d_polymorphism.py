#it refers to methods/functions/operators with the same name that can be executed on many objects or classes.
"""
# Create the Cat class
class Cat:
  def sound(self):
    print("Meow")

# Create the Fox class
class Fox:
  def sound(self):
    print("Wa-pa-pa-pa-pa-pow!")

# Create objects and loop
c1 = Cat()
f1 = Fox()

for animal in (c1, f1):
  animal.sound()


"""

#Car, Boat, and Plane, and they all have a method called move()
class Car:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Drive!")

class Boat:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Sail!")

class Plane:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")     #Create a Plane object

for x in (car1, boat1, plane1):
  x.move()

#private by using a double underscore __ prefix:
#to access a private property, you can create a getter method:
"""
class Person:
    def __init__(self, name , age):
        self.name=name
        self.__age=age #private __ use underscore
    def get_age(self): #to access the private element using getter
        return self.__age
p1=Person("Tobias",25)
print(p1.get_age())
#setting the value of private element using set
p1.set_age(26)
print(p1.get_age())

#using _ (single underscore)[protected property]-It tells other programmers that the property is intended for internal use, but Python doesn't enforce this restriction.
"""

# Create the ScoreBoard class
class ScoreBoard:
  def __init__(self, score):
    self.__score = score

  def get_score(self):
    return self.__score

# Create an object
s1 = ScoreBoard(0)

# Print the score
print(s1.get_score())

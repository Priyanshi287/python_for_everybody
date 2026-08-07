#An inner class is a class defined inside another class. The inner class can access the properties and methods of the outer class.
class Computer:
  def __init__(self):
    self.cpu = self.CPU()
    self.ram = self.RAM()

  class CPU:#inner class
    def process(self):
      print("Processing data...")

  class RAM:#inner class
    def store(self):
      print("Storing data...")

computer = Computer()
computer.cpu.process()
computer.ram.store()

#dir() command list the internal capabilities
y="hello"
dir(y)

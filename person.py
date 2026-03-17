class Person:
    def __init__(self):
      self.name = input("enter the name ")
      self.age = int(input("enter the age "))

    def display(self):
        print(self.name,self.age)


p1 = Person()
p1.display()
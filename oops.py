#OOP = Object Oriented Programming
#It’s a style of coding that organizes code into classes and objects.

# | Concept         | Meaning                                                         |
# | --------------- | --------------------------------------------------------------- |
# | Class       | A blueprint (template) for creating objects                     |
# | Object      | An actual thing created from a class                            |
# | Method      | A function inside a class                                       |
# | Constructor | A special method (_init_) that runs when creating an object |
# | Attribute   | Variables inside a class/object        
# 
# 
class Person:
    def __init__(self, name, age):
        self.name = name     # attribute
        self.age = age       # attribute

    def greet(self):          # method
        print(f"Hello, my name is {self.name} and I'm {self.age} years old.")

# Create object (instance)
p1 = Person("Firdouse", 25)
p1.greet()

p2 = Person('john',20)
p2.greet()

# p1.age = 26
# print(p1.age)


# def calculator(a,b):
#     return a + b


# print(calculator(5,10))
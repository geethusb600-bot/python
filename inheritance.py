#inheritance


class Person:
    def __init__(self):
        self.fname = input("enter first name ")
        self.lname = input("enter the last name ")

    def abc_(self):
        print(self.fname, self.lname)


class Employee(Person):
    def __init__(self):
        super().init()
        self.salary = int(input("enter the salary "))

    def show(self):
        super().abc_()
        print(self.salary)


e1 = Employee()
e1.show()
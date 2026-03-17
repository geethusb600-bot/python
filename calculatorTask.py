class Calculator:
    def __init__(self):
        self.num1 = int(input("enter a number : "))
        self.num2 = int(input("enter a number : "))
        
    def addition(self):
        print(self.num1 + self.num2)


    def substraction(self):
        print(self.num1 - self.num2)


    def multiplication(self):
        print(self.num1 * self.num2)

    def division(self):
        print(self.num1 / self.num2)


r1 = Calculator()
r1.addition()
r1.substraction()
r1.multiplication()
r1.division()
    
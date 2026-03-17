class rectangle:
    def __init__(self):
        self.length = int(input("enter the lenght "))
        self.width = int(input("enter the width ") )
        
    def area(self):
        print(self.length * self.width)

p1 = rectangle()
p1.area()
        
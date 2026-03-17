class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    
    def start(self, a):
      self.a = a
      return self.a, self.brand, self.year 
    
    def stop(self, b):
       self.b = b
       return self.b
    

s1 = Car('BMW', 1970)
print(s1.start("car has started"))
print(s1.stop("car has stopped"))

#ADVANCED CALCULATOR
try:
    while True:
        def add(a, b):
            return a + b


        def sub(a, b):
            return a - b


        def mul(a, b):
            return a * b


        def div(a, b):
            if b == 0:
                print("any number cant be divided by 0")
            else:
                return a / b


        a = int(input("enter 1st number: "))
        b = int(input("enter 2nd number: "))
        operator = input("chose operations(+,-,*,/): ")

        if operator == "+":
            print(add(a, b))
        elif operator == "-":
            print(sub(a, b))
        elif operator == "*":
            print(mul(a, b))
        elif operator == "/":
            print(div(a, b))
        else:
            print("invalid value")
        x = input("do you want try another calculation?: yes/no ")
        if x.upper() == "YES":
            continue
        if x.upper() == "NO":
            break
except(ValueError):
    print("invalid value")
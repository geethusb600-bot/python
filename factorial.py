def factori():
    a = int(input("enter a number : ")) #9
    factorial = 1
    while a > 0:
        factorial *= a
        a = a - 1
        print(factorial)

factori()
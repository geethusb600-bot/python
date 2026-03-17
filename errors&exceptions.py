# An error is what stops your program from running.

# Two main types:

# Syntax Error → you wrote something wrong.

# Exception → code is correct, but something went wrong while running.


# 🧩 Example 1 – Syntax Error
# print("Hello"

# 🧩 Example 2 – Exception
# print(10 / 0)


# | Exception           | Meaning                                            |
# | ------------------- | -------------------------------------------------- |
# | ZeroDivisionError | Division by zero                                   |
# | ValueError        | Wrong type of value (like converting “abc” to int) |
# | NameError         | Using a variable that doesn’t exist                |
# | TypeError         | Doing operation on wrong data types                |
# | IndexError        | Accessing invalid index in list                    |
# | KeyError          | Accessing missing key in a dictionary              |



try:
    num = int(input("Enter a number: "))
    print(10 / num)
except ZeroDivisionError:
    print("You can’t divide by zero!")
except ValueError:
    print("That’s not a number!")
finally :
    print('this is the final block')
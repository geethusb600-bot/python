class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        if self.marks >= 50:
            print(self.name, "Passed ✅")
        else:
            print(self.name, "Failed ❌")

s1 = Student("Ali", 80)
s2 = Student("Sara", 40)

s1.result()
s2.result()
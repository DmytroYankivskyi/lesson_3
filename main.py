class Student:
    i = 0
    print("Hi")

    def __init__(self, height=160):
        self.height = height
        print(self)
        Student.i += 1

first_student = Student()
second_student = Student(height = 180)

print(first_student.height)
print(second_student.height)

print(Student.i)
print("__")
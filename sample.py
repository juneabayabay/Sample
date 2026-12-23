class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def say_hello(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old. My grade is {self.grade}.")

student = Student("John", 20, 30)
student.say_hello()x


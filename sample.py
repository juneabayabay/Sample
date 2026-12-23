class Student:
    def __init__(self, age, grade):
        self.age = age
        self.grade = grade

    def say_hello(self):
        print(f"I am {self.age} years old. My grade is {self.grade}.")

student = Student( 20, 30)
student.say_hello()x


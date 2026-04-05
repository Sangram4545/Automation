class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name}."

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def get_id(self):
        return f"My student ID is {self.student_id}."

student = Student("Kaitlyn", 21, "S12345")
print(student.greet())
print(student.get_id())
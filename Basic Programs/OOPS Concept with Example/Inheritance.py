class Parent:
    speak=['English']

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.speak.append('German')

c1 = Child()
print(c1.speak)


class Dog:
    species = "Canis familiaris"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} is {self.age} years old"

    def speak(self, sound):
        return f"{self.name} says {sound}"

class JackRussellTerrier(Dog):
    pass

class Dachshund(Dog):
    pass

class Bulldog(Dog):
    pass

J1 = JackRussellTerrier("Miles",4)

print(J1)
print(J1.speak('bow wow'))

D1=Dachshund('Duke',4)
print(D1.species)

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
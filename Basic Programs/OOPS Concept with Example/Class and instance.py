class MyClass:
    class_attribute = "I am a class attribute"
    #Defined within the class block but outside of methods

    # Accessing class attribute
print(MyClass.class_attribute)

# Modifying class attribute
MyClass.class_attribute = "New value for class attribute"
print(MyClass.class_attribute)


class Car:
    def __init__(self, brand, model):
        # Instance attributes :Defined within methods, typically the __init__ constructor
        self.brand = brand
        self.model = model

# Creating instances of the Car class
car1 = Car("Toyota", "Camry")
car2 = Car("Honda", "Civic")

# Accessing instance attributes
print(f"{car1.brand} {car1.model}")
print(f"{car2.brand} {car2.model}")
class Dog:
    def __init__(self, name, age):
        self.name = name   # attribute
        self.age = age     # attribute

    def speak(self):       # method/function
        return f"{self.name} says Woof! and age is : {self.age}"

dog1 = Dog("Buddy", 3)
print(dog1.speak())


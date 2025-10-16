# 2.2) Base class Animal and derived classes
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

class Dog(Animal):
    def bark(self):
        print(f"{self.name} says: Woof! Woof!")

class Cat(Animal):
    def meow(self):
        print(f"{self.name} says: Meow!")

# Example usage
dog = Dog("Buddy")
dog.eat()
dog.bark()

cat = Cat("Whiskers")
cat.eat()
cat.meow()

# 2.3) Polymorphism example
class Animal:
    def make_sound(self):
        print("Some generic sound")

class Dog(Animal):
    def make_sound(self):
        print("Woof! Woof!")

class Cat(Animal):
    def make_sound(self):
        print("Meow!")

class Bird(Animal):
    def make_sound(self):
        print("Tweet! Tweet!")

# Demonstrate polymorphism
animals = [Dog(), Cat(), Bird()]
for animal in animals:
    animal.make_sound()

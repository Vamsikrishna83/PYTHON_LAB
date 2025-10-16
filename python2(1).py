# 2.1) Car class with attributes and methods
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start(self):
        print(f"{self.year} {self.make} {self.model} is starting...")

    def stop(self):
        print(f"{self.year} {self.make} {self.model} has stopped.")

# Example usage
my_car = Car("Toyota", "Corolla", 2022)
my_car.start()
my_car.stop()

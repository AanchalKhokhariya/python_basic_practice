class Vehicle:
    color = "White"
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(Vehicle):
    pass

class Car(Vehicle):
    pass

obj = Bus("Volvo",120,12)
print("Color:",obj.color,"Car Name:", obj.name, "Speed:", obj.max_speed, "Mileage:", obj.mileage)

car = Car("Tigor", 240, 18)
print("Color:",car.color,"Car Name", car.name, "Speed:", car.max_speed, "Mileage:", car.mileage)
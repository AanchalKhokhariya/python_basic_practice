class Vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
class Bus(Vehicle):
    def __init__(self, name, max_speed, mileage):
        super().__init__(name,max_speed,mileage)
        print(self.name)
        print(self.max_speed)
        print(self.mileage)
x = Bus("tyuio",190,12)




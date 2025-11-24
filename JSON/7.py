import json

class Vehicle:
    def __init__(self, name, engine, price):
        self.name = name
        self.engine = engine
        self.price = price

json_data = '{ "name": "Toyota Rav4", "engine": "2.5L", "price": 32000 }'

data = json.loads(json_data)

vehicleObj = Vehicle(**data)

print(vehicleObj.name, vehicleObj.engine, vehicleObj.price)

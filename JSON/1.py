import json
data = {"key1" : "value1", "key2" : "value2"}

try:
    print(json.dumps(data))
    print(type(data))
except (TypeError,ValueError) as e:
    print("Error converting data",{e})

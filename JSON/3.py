import json
Json = {"key1": "value1", "key2": "value2"}
try:
    a = json.dumps(Json,indent=4)
    print(a)
except (TypeError,ValueError) as e:
    print("Error getting a preety print",{e})
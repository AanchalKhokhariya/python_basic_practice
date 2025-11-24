import json

Json = """{"key1": "value1", "key2": "value2"}"""
try:
    a = json.loads(Json)
    key2 = a.get("key2")
    print(key2)
except json.JSONDecodeError as e:
    print("Error accessing the value",{e})
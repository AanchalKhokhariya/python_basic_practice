import json
Json = {"id" : 1, "name" : "value2", "age" : 29}

try:
    print(json.dumps(Json,sort_keys=True,indent=4))
except (ValueError, TypeError) as e:
    print("Error sorting keys",{e})
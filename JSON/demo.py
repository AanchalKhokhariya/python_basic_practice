import json

ini_string = "{'akshat' : 1, 'nikhil' : 2}"

print ("initial string", ini_string)

try:
    json_object = json.loads(ini_string)
    print(json_object)
    print ("Is valid json? true")
except ValueError as e:
    print ("Is valid json? false")
dict1 = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"}

a = {i: dict1[i] for i in dict1.keys()& {'name','salary'}}
print(a)
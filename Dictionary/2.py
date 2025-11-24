x = {'name': 'Alice', 'age': 35, 'city': 'New York', 'profession': 'Doctor'}
del x['profession']
if 'age' in x:
    print('Key exists')
else:
    print("Not")
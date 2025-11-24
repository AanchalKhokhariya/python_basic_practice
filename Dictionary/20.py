dict1 = {'a': 1, 'b': 2, 'c': 3}             
dict2 = {'x': 10, 'y': 20, 'z': 10}          

def unique(dict2):
    return len(set(dict2.values())) == len(dict1)
print(unique(dict2))
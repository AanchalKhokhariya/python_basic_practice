roll_number = [47, 64, 69, 37, 76, 83, 95, 97]
dict = {'Jhon':47, 'Emma':69, 'Kelly':76, 'Jason':97}
v = [value for value in dict.values()]
print(v)
a = []
for i in roll_number:
    if i in v:
        a.append(i)
print(a)
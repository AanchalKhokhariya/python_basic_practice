li1 = [10, 20, 25, 30, 35]
li2 = [40, 45, 60, 75, 90]
li3 = []

for i in li1 + li2:
    if i % 2 != 0:
        li3.append(i)
print(li3)
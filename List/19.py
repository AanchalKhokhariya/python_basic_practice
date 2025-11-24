li1 = [10, 20, 30, 40]
li2 = [100, 200, 300, 400]
r = li2[::-1]
a = []
for i in range(len(li1)):
    a.append((li1[i],r[i]))
print(a)

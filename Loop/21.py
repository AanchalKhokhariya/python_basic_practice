li = [1, [2, 3], [4, 5, 6], 7, [8, 9]]
li1 = []
for i in li:
    if isinstance(i, list):
        li1.extend(li(i))
    else:
        li1.append(i)
print(li)
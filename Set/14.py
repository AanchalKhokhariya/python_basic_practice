list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
li3 = []
for i in list1+list2:
    if i not in li3:
        li3.append(i)
print(li3)
        
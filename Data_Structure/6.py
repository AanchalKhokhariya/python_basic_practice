li1 = {23, 42, 65, 57, 78, 83, 29}
li2 = {57, 83, 29, 67, 73, 43, 48}
a = li1 & li2
print(a)
for i in a:
    li1.discard(i)
print(li1)
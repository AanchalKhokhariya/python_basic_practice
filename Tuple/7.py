tup1 = (10, 20, 30, 40)
for i in range(len(tup1)):
    print(tup1[i], end="\n")

tup1 = (11, 22)
tup2 = (99, 88)
a = tup1,tup2 = tup2,tup1
print(tup1)
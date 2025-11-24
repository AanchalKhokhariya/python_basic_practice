tup1 = (1, 2, 2, 3, 4, 4, 5)
tup2 = ()
for i in tup1:
    if i not in tup2:
        tup2 = tup2 + (i,)
print(tup2)

li = [11, 45, 8, 23, 14, 12, 78, 45, 89]
li1 = len(li) // 3
a = li[:li1]
print(a)
print(a[::-1])
b = li[li1:2*li1]
print(b)
print(b[::-1])
c = li[2 * li1:]
print(c)
print(c[::-1])
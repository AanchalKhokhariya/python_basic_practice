s1 = "Abc"
s2 = "Xyz"
b = s2[::-1]
for i in range(len(s1)):
    a = s1[i] + b[i]
    print(a,end='')
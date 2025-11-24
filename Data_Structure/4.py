li1 = [11, 45, 8, 11, 23, 45, 23, 45, 89]
dict = {}
for i in li1:
    if i in dict:
        dict[i] +=1
    else:
        dict[i] = 1
print(dict)

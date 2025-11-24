li1 = [5, 2, 8, 1, 9]
n = len(li1)
for i in range(n):
    for j in range(0,n-i-1):
        if li1[j] > li1[j+1]:
            li1[j],li1[j+1] = li1[j+1],li1[j]
print(li1)
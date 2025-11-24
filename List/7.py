sports = ['Cricket', 'Football', 'Hockey', 'Football', 'Tennis']
a = {}
for i in sports:
    if i in a:
        a[i]+=1
    else:
        a[i]=1
print(a)
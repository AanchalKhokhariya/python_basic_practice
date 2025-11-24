with open('sample.txt','r')as fp:
    a = fp.read().split()
    w = len(a)
print(w)
with open('sample.txt','r') as fp:
    a = fp.read()
    count = a.count('hello')    
print(count)
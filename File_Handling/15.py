with open('sample.txt','r') as fp:
    a = fp.read()
    re = a.replace('Kitty','Tom!')
with open('sample.txt','w') as fp:
    fp.write(re)
with open('input.bin','rb') as fp:
    a = fp.read()

with open('output.bin','wb') as fp:
    fp.write(a)
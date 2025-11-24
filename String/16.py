str1 = 'I am 25 years and 10 months old'
a = ''.join(i for i in str1 if i.isdecimal())
print(a)
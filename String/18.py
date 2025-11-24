import string
str1 = '/*Jon is @developer & musician!!'
s = '#'
for i in string.punctuation:
    str1 = str1.replace(i,s)
print(str1)
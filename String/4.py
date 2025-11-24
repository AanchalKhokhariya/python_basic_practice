str1 = "PyNaTive"
a = ''.join([char for char in str1 if char.islower()])
b = ''.join([char for char in str1 if char.isupper()])
print(a+b)
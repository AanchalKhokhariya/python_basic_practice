str1 = "Emma25 is Data scientist50 and AI Expert".split()
a = []
for i in str1:
    if any(char.isalpha() for char in i) and any(char.isdigit() for char in i):
        a.append(i)
for i in a:
    print(i)
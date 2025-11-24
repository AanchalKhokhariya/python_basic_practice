a = input("Enter a string: ")
flag = 0
for i in range(9):
    if str(i) in a:
        flag = 1
        break
if flag == 1:
    print("The string contains at least one digit.")
else:
    print("The string does not contain any digits.")
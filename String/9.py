str1 = "PYnative29@#8496"
total = 0
count = 0
for i in str1:
    if i.isdigit():
        total += i
        count += 1
print(total/count)
print(total)
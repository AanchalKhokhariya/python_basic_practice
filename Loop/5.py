n = [12, 75, 150, 180, 145, 525, 50]
a = []
for i in n:
    if i%5 == 0:
        if i>500:
            break 
        if i>150:
            continue
        a.append(i)
print(a)
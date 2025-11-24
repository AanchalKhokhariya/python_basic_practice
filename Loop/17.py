n = int(input("Enter n:"))
sum=0
term = int(input("Enter term:"))
for i in range(1,term+1):
    sum += int(str(n)*i)
print(sum)
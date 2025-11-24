n = int(input("Enter n:"))
fibo = [0,1]
for i in range(2,n):
    a = fibo[i-1]+fibo[i-2]
    fibo.append(a)
print(fibo)
n = int(input("Enter num:"))
rev = int(str(n)[::-1])
if n == rev:
    print("Palindrome")
else:
    print("Not")
str1 = "P@#yn26at^&i5ve"
digit = sum(char.isdigit() for char in str1)
letter = sum(char.isalpha() for char in str1)
spechar = sum(char for char in str1 if not digit or letter)
print(digit)
print(letter)
print(spechar)
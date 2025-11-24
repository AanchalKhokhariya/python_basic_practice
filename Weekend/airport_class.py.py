from datetime import datetime

passengers = [
    ("Ravi", "Economy", 65, "09:30", False),
    ("Meena", "Business", 40, "09:00", False),
    ("Anita", "Economy", 75, "09:15", True),
    ("David", "First", 30, "10:00", False),
    ("Lata", "Business", 62, "09:05", True),
    ("Rahul", "Economy", 25, "08:45", False),
    ("Kavita", "Premium Economy", 70, "09:10", False)
]

num = {"First": 1, "Business": 2, "Premium Economy": 3, "Economy": 4}

def condition(p):
    name, cl, age, time, ast = p
    return (
        num[cl],              
        not ast,                 
        age < 60,                   
        datetime.strptime(time, "%H:%M")  
    )

li = sorted(passengers, key=condition)

for i, (name, cl, age, time, ast) in enumerate(li):
    a = ""
    if ast and age >= 60:
        a = " - Senior + Assistance"
    elif ast:
        a = " - Assistance"
    elif age >= 60:
        a = " - Senior"
    print(f"{i+1}. {name} ({cl}{a})")


age = int(input("enter your age: "))

if age < 13:
    print("you cannot pass")

elif 13 <= age <= 17:
    print("youth class")

elif 18 <= age <= 59:
    print("general class")

elif age >= 60:
    print("senior class")
    

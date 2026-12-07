age1 = int(input("Enter first age: "))
age2 = int(input("Enter second age: "))
age3 = int(input("Enter third age: "))

if age1 >= age2 and age1 >= age3:
    print("Oldest age is:", age1)
elif age2 >= age1 and age2 >= age3:
    print("Oldest age is:", age2)
else:
    print("Oldest age is:", age3)
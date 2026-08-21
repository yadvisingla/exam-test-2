def addition_1(a, b):
    return a + b

def subraction_2(a, b):
    return a - b

def multiplication_3(a, b):
    return a * b

def division_4(a, b):
    return a / b

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

print("CHOOSE THE OPERATION FOR YOUR CALCULATION")
c = input("1. addition y/n: ")
d = input("2.subtraction y/n: ")
e = input("3.multiplication y/n: ")
f = input("4.division y/n: ")

if c == "y":
    
    print("the addition of the chosen numbers is:", addition_1(a, b))
if d == "y":
    print("the subtraction of the chosen numbers is:", subraction_2(a, b))
if e == "y":
    print("the multiplication of the chosen numbers is:", multiplication_3(a, b))
if f == "y":
    print("the division of the chosen numbers is:", division_4(a, b))




    
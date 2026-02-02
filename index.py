num1 = int(input("enter first number"))
num2 = int(input("enter second number"))
arthimetic_sign = input("enter the arthimetic operation")

option = 2

if option == "+":
    z = num1 + num2
elif option == "-":
    z= num1 - num2
elif option == "*":
    z= num1 * num2
else:
    z = num1 * num2

print(z)

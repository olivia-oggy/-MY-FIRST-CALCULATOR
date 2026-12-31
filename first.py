
print("🎉 HAPPY NEW YEAR 2027 🎉")

print("===================================")
print("          OGGY ")
print("     © 2027 | Python Project")
print("       MY FIRST CALCULATOR")
print("===================================")

print("1 - ADD")
print("2 - SUBTRACT")
print("3 - MULTIPLY")
print("4 - DIVIDE")

option = int(input("Choose an operation: "))

if option in [1, 2, 3, 4]:

    num1 = float(input("Enter 1st number: "))
    num2 = float(input("Enter 2nd number: "))

    if option == 1:
        result = num1 + num2

    elif option == 2:
        result = num1 - num2

    elif option == 3:
        result = num1 * num2

    elif option == 4:
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Cannot divide by zero!"

    print("The result is:", result)

else:
    print("Invalid operation entered!")


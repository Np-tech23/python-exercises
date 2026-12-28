#Python Calculator

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

operator = input("Enter the operator (+, -, *, /, **, %): ")

if operator == "+":
    result = a + b
    print(f"The result is: {result}")
    
elif operator == "-":
    result = a - b
    print(f"The result is: {result}")
    
elif operator == "*":
    result = a * b
    print(f"The result is: {result}")

elif operator == "/":
    if b != 0:
        result = a / b
        print(f"The result is: {result}")
    else:
        print("Error: Division by zero is not allowed.")

elif operator == "**":
    result = a ** b
    print(f"The result is: {result}")
elif operator == "%":
    if b != 0:
        result = a % b
        print(f"The result is: {result}")
    else:
        print("Error: Division by zero is not allowed.")
        
else:
    print("Error: Invalid operator. Please use one of the following: +, -, *, /, **, %.")

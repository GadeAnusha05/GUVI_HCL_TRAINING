# basic_calculator.py
# A simple calculator using if-elif-else

# Take input from the user
num1 = float(input("Enter the first number: "))
operator = input("Enter the operator (+, -, *, /, %): ")
num2 = float(input("Enter the second number: "))

# Perform calculation based on the operator
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."
elif operator == "%":
    if num2 != 0:
        result = num1 % num2
    else:
        result = "Error! Modulo by zero."
else:
    result = "Invalid operator!"

# Display the result
print("Result:", result)

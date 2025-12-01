a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
try:
    result = a / b
    print(f"The result of {a} divided by {b} is {result}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
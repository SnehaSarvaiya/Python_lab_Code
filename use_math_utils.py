import math_utils

num = int(input("Enter a non-negative integer: "))

print(f"The factorial of {num} is {math_utils.factorial(num)}")

if math_utils.check_prime(num):
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")

print(f"First {num} Fibonacci numbers: {math_utils.generate_fibonacci(num)}")

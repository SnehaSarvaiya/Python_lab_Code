# Write Python program that uses a recursive function to compute the factorial of a
# given non-negative integer.
def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n - 1)
n = int(input("Enter a non-negative integer: "))
print(f"The factorial of {n} is {fact(n)}")
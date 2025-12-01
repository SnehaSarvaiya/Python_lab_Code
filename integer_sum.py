# Write Python program that uses a recursive function to find the digital sum of a
# given integer.
n = int (input("Enter a non-negative integer: "))
def digital_sum(n):
    if n == 0:
        return 0
    else:
        return n % 10 + digital_sum(n // 10)
print(f"The digital sum of {n} is {digital_sum(n)}")
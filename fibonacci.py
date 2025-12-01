# def fibonacci(n):
#     if n <= 0:
#         return 0
#     elif n == 1:
#         return 1
#     return fibonacci(n - 1) + fibonacci(n - 2)
# n = int(input("Enter a positive integer: "))
# print(f"Fibonacci({n}) =", fibonacci(n))
n = int(input("Enter a positive integer: "))
a ,b = 0,1
# for _ in range(n):
#     print(a, end=' ')
#     a, b = b, a + b
while a <= n:
    print(a, end=' ')
    a, b = b, a + b
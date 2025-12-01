n = int(input("Enter a number: "))
sum = 0
for i in range(2, n):
    is_prime = True
    for j in range(2, int(i ** 0.5) + 1):  # Check up to square root of i
        if i % j == 0:
            is_prime = False
            break
    if is_prime:
        print("prime numbers are : ", i)
        if i%2 ==0:
         sum += i   
print("Sum of even prime numbers is : ", sum)
for i in range(2, n):
    is_Composite = False
    for j in range(2, int(i ** 0.5) + 1):  # Check up to square root of i
        if i % j == 0:
            is_Composite = True
            break
    if is_Composite:
        print("Composite numbers are : ", i)


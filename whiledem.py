m = int(input("Enter a number: "))
n = int(input("Enter another number: "))
def gcd(m,n):
 if m < n:
  (m,n) = (n,m)
 while m%n != 0:
  (m,n) = (n,m%n)
 return(n)
print("The GCD of {m} and {n} is " ,gcd(m,n))
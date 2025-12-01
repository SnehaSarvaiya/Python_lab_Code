n = int(input("Enter a number : "))
def factors(n):
 flist = []
 for i in range(1,n+1):
  if n%i == 0:
   flist = flist + [i]
 return(flist)
print("Factors of", n, "are", factors(n))

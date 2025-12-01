x = int(input("enter value of x"))
n = int(input("enter the value of n : "))
def cal(x,n):
  ans = 1
  for i in range(0 , n):  
    ans *= x
  sum = x+n
  return ans , sum
print( cal(x,n))  # Output: 8
x = input("Enter a number (1-4): ")
x = int(x)
def f1(x):
 return x+2
def f2(x):
 return x*2
def f3(x):
 return x**2
def f4(x):
 return x-2
if x == 1:
 y = f1(x)
 print(y)
elif x == 2:
 y = f2(x)
 print(y)
elif x == 3:
 y = f3(x)
 print(y)
else:
 y = f4(x)
 print(y)
print("Done")



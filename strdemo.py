s = "hello"
print(s)
t = s + " , there !"
print(t)
print (s[0])
print(s[-4])
print(s[1:4])
s = s[0:3] + "y"
print(s)
print(s[1:])  # prints from index 1 to the end
# this is a comment
print(s[1:4])  # prints from index 1 to index 3
name = "Sneha"
age = 21
print("My name is {} and I am {} years old".format(name, age))
print(f"My name is {name} and I am {age} years old")  # f-string
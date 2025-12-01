#positional Argument
def add_numbers( a , b,c):
    return a + b +c
print(add_numbers(5, 3, 2))
#default Argument
# def multiply_numbers(a, b=1):
def student_details(name, age=18):
    return f"Name: {name}, Age: {age}"
print(student_details("Alice"))
print(student_details("Bob", 20))
#keyword Argument
#scope of variables
#dynamically typed
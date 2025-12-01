# list is a mutable data type in python
# its a ordered collection of item
# we can store multiple data types value in list
names = ["sneha", "snehal", "snehalata", "snehalata sharma", "sneha sharma"]
print(names[0])
print(names[-1])
print(names[1:4])
names[0] = "snehal"
print(names)
# nested list
nested = ["sneha", ["snehal", "snehalata"],["25", "26"]]
print(nested[0])
print(nested[1])
print(nested[2])
# access a element of nested list
print(nested[1][0])
print(nested[1][1])
print(nested[2][0])
print(nested[1][-1])
# functions of list
# 1 append
names.append(49)
print(names)
# 2 insert
names.insert(1,"Sarvaiya")
print(names)
# 3 sort 
names.sort
print(names)
# not supported between instances of 'int' and 'str'
# 4 len
print(len(names))
# 5 remove
names.remove(49)
print("successfully removed")
names.sort()
print(names)
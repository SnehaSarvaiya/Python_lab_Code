x = 5
y = x
x = 7
print(y)
y = x
print(y)
list1 = [1,3,5,10]
list2 = list1
list1[2] = 4
print(list2[2])
list2 = list1[:]
print(list2)
list1[1] = 12
print(list2)
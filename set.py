a = {"ram","40","banana"}
b = a
a.add("40.4")
print(a)
a.add("apple")
print(a)
a.remove("ram")
print(a)
a.pop()
print(a)
a.discard("mango")
print(a)
print(b)
c = {2,4,6,8,10}
print(a.union(c))
print(a.intersection(c))
print(a.difference(c))
print(a.symmetric_difference(c))
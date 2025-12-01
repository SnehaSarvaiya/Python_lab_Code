# class Animal:
#     def bark(self):
#         print("woof")
# d = Animal()
# d.bark()
class Person:
    def __init__(self ,name ,age,id):
       self.name = name
       self.age = age
       self.id = id
p1 = Person("sneha",21,34)
p2 = Person("Bhakti",22,8)
print(p1.name)
print(p2.name)
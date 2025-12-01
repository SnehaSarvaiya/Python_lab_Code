class Rectangle:
   def __init__(self,length,width):
    self.__length = length
    self.__width = width
   def area(self):
        return self.__length*self.__width
class Circle(Rectangle):
    def __init__(self,radius):
        self.__radius = radius
    def area(self):
        return 3.14*self.__radius*self.__radius
obj = [Circle(4),Rectangle(2,3)]
for shape in obj:
    print(f"Area: {shape.area()}")
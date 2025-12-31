# 1.Create a package graphics with modules rectangle, circle and sub-package 3D-graphics with modules cuboid and sphere. Include methods to find area and perimeter of respective figures in each module. Write a program that finds area and perimeter of figures by different importing statements.
'''
from Graphics import rectangle, circle
from Graphics.ThreeDgraphics import cuboid, sphere
# Rectangle
length = int(input("Enter length of rectangle: "))
breadth = int(input("Enter breadth of rectangle: "))
print("Rectangle Area:", rectangle.area(length, breadth))
print("Rectangle Perimeter:", rectangle.perimeter(length, breadth))

# Circle
radius = int(input("\nEnter radius of circle: "))
print("Circle Area:", circle.area(radius))
print("Circle Perimeter:", circle.perimeter(radius))
# Cuboid
length = int(input("\nEnter length of cuboid: "))   
breadth = int(input("Enter breadth of cuboid: "))
height = int(input("Enter height of cuboid: "))
print("Cuboid Surface Area:", cuboid.Surface_area(length, breadth, height))
print("Cuboid Volume:", cuboid.Volume(length, breadth, height))
# Sphere
radius = int(input("\nEnter radius of sphere: "))
print("Sphere Surface Area:", sphere.surface_area(radius))
print("Sphere Volume:", sphere.volume(radius))

'''
# 2.Create a user-defined module to perform basic arithmetic operations. Import it into another program to perform arithmetic operations on two numbers given as input.

from ArithmeticOperations import addition, subtraction, multiplication, division
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Addition:", addition.add(num1, num2))
print("Subtraction:", subtraction.sub(num1, num2))
print("Multiplication:", multiplication.mul(num1, num2))
print("Division:", division.div(num1, num2))


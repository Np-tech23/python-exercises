#circle area and circumference calculator
import math

r = float(input("Enter the radius of the circle: "))

area = math.pi * pow(r,2)
circumference = 2*math.pi*r

print("The area of the circle with radius {r} is: {area}".format(area=area, r=r))
print("The circumference of the circle with radius {r} is: {circumference}".format(circumference=circumference, r=r))
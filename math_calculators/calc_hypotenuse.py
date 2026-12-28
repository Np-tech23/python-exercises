##E-2- calculate the hypotenuse of a right-angled triangle using Pythagoras theorem

import math

a = float(input("The height of the triangle is: "))
b = float(input("The base of the triangle is: "))
c = math.sqrt(pow(a,2) + pow(b,2))
print("The hypotenuse of the right-angled triangle is: {c}".format(c=c))
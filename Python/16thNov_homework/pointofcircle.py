import math
(x,y)= eval(input("Enter a tuple of (x co-ordinate,y co-ordinate) : "))
r = int(input("Enter radius of the circle : "))
d = math.sqrt(x**2+y**2)
if d > r:
    print("Point is outside the circle")
elif d <r:
    print("Point is inside the circle")
else:
    print("Point is on the circle")
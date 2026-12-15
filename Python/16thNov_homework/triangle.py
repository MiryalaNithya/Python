import math
a = float(input("Enter 1st side: "))
b = float(input("Enter 2nd side: "))
c = float(input("Enter 3rd side: "))
if a+b>c and b+c>a and c+a>b:
    if a==b and b==c:
        print("Equilateral Triangle")
        print(f'"Area =", {math.sqrt(3)/4*a**2:.2f} ')
    if a==b or b==c or c==a:
        if a!=b or b!=c:
            print("Isoscles triangle")
            print("Perimeter = ", a+b+c)
    if a!=b and b!=c and c!=a:
        print("Scalene triangle ")
        s=(a+b+c)/2
        area=math.sqrt(s*(s-a)*(s-b)*(s-c))
        perimeter=a+b+c
        print("Area = ",area)
        print("Perimeter = ", perimeter)
if a+b<c or b+c<a or c+a<b:  
    print("Not a triangle")

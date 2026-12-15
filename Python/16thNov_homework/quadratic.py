import math

a=int(input("Enter value of a: "))
b=int(input("Enter value of b: "))
c=int(input("Enter value of c: "))

if a==0:
    print("Value of a cannot be 0")

else:
    d = b**2-4*a*c

    if d>0:
        r1=(-b+math.sqrt(d))/(2*a)
        r2=(-b-math.sqrt(d))/(2*a)
        print("Roots are Real and distinct")
        print("Root 1 :", r1)
        print("Root 2 :", r2)

    elif d==0:
        r=(-b)/(2*a)
        print("Roots are Real and Same")
        print("Root1 :", r)
        print("Root2 :", r)

    elif d<0:
        real=(-b)/(2*a)
        imaginary=math.sqrt(-d)/(2*a)
        print("Roots are Complex (or) Imaginary")
        print("Root1 :",complex(real,imaginary))
        print("Root2 :",complex(real,-imaginary))
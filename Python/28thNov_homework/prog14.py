import math

def cos(x):
    x = math.radians(x)
    s = 0

    for i in range(10):
        p = 2 * i
        s += (-1)**i * x**p / math.factorial(p)

    return s

n = float(input("Enter angle in degrees: "))
print("cos(", n, ") =", round(cos(n), 5))
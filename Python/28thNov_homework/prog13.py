import math

def sinx(x):
    x = math.radians(x)
    s = 0

    for i in range(10):
        p = 2 * i + 1
        s += (-1)**i * x**p / math.factorial(p)

    return s

n = float(input("Enter angle in degrees: "))
print("sin(", n, ") =", round(sinx(n), 5))
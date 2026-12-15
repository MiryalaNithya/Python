import math

def exp(x):
    s = 0

    for i in range(10):
        s += x**i / math.factorial(i)
    return s

n = float(input("Enter a number: "))
b = exp(n)
print("e power", n, "=", round(b, 5))
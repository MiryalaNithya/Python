def power(a, b):
    res = 1

    for i in range(abs(b)):
        res = res * a

    if b < 0:
        res = 1 / res

    return res

a = float(input("Enter base: "))
b = int(input("Enter exponent: "))

print("Result =", power(a, b))
def biggest(a, b):
    if a > b:
        return a
    else:
        return b

def largest(a, b, c):
    x = biggest(a, b)
    y = biggest(x, c)
    return y

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

print("Largest number =", largest(a, b, c))
n = int(input("Enter a decimal number: "))
b = ""

while n > 0:
    r = n % 2
    b = str(r) + b
    n = n // 2

print("Binary number:", b)
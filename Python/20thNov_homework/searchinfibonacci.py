x = int(input("Enter value to be searched: "))

a = 0
b = 1

while a < x:
    a, b = b, a+b

if a == x:
    print("Found")
else:
    print("Not found")
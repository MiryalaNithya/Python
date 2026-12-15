def primenumber(a):
    for i in range(2, (a//2)+ 1):
        if (a % i) == 0:
            return False
    return True

a=int(input("Enter a number: "))
x= primenumber(a)
if x==True:
    print(a, "is a prime number")
else:
    print(a, "is not a prime number")



'''
8) Write  functions  for  Gcd(or  Hcf)  and  Lcm  of  2  numbers
     Inputs : 12  and   15
     Gcd : 3
     Lcm : (12 * 15) / 3 = 60
     
     Inputs : 4  and  7
     Gcd : 1
     Lcm : (4 * 7) / 1 = 28
    
     Inputs :  0  and  7
     Gcd : 7
     Lcm : (0 * 7) / 7 = 0

    Lcm  formula :  Product  of  the  two  numbers / gcd

'''
def gcd(a, b):
    if a == 0:
        return abs(b)
    if b == 0:
        return abs(a)

    for i in range(1, min(a,b)+1):
        if a % i == 0 and b % i == 0:
            g = i
    return g

def lcm(a,b):
    g = gcd(a,b)
    if g == 0:
        return 0
    r = (a*b)//g
    return abs(r)

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("GCD:", gcd(a,b))
    print("LCM:", lcm(a,b))

except ValueError:
    print("Please enter valid integers")
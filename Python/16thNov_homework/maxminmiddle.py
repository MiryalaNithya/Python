a=float(input("Enter first input: "))
b=float(input("Enter second input: "))
c=float(input("Enter third input: "))
max = a
min =b
middle = a+b+c-(max-min)
if a> b and a>c:
    max = a
if a<b and b>c:
    max=b
if a<c and b<c:
    max=c
if a<b and a<c:
    min =a 
if a>b and b<c:
    min =b
if a>c and b>c:
    min =c
middle=(a+b+c)-(max+min)
print("Largest input: ",max)
print("smallest input: " ,min)
print("Middle input: ",middle)
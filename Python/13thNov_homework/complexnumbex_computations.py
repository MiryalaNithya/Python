try:
    c1=eval(input("Enter first complex number:"))
    c2=eval(input("Enter second complex number:"))
    s = c1+c2
    diff= c1-c2
    product = c1*c2
    division = c1/c2
    print("Sum:",s)
    print("Difference:",diff)
    print("Product:",product)
    print("Division:",division)
except:
    print("Please enter complex number")
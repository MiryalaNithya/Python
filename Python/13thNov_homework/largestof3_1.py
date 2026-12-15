#Write  a  program  to  determine  largest  of  three  numbers  with  if  and  else
try:
    a = eval(input("Enter first number: "))
    b = eval(input("Enter second number: "))
    c = eval(input("Enter third number: "))

    if a > b:
        if a > c:
            print("Largest number:", a)
        else:
            print("Largest number:", c)
    else:
        if b > c:
            print("Largest number:", b)
        else:
            print("Largest number:", c)

except:
    print("Invalid input")
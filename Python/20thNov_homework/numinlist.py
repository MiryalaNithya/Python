l=eval(input("Enter any list: "))
ch='y'
while ch=='y':
    n=eval(input("Enter the element to be searched:"))
    c=0
    for i in range(len(l)):
        if l[i]==n:
            c+=1
    if c==1:
        print("Found at index :", i)
    else:
        print("Not found")
    ch = input("Would you like to search for another element (y / n) ?: ")
  
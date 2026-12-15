l=eval(input("Enter any list: "))
ch='y'
while ch=='y':
    n=eval(input("Enter the element to be searched:"))
    c=0
    for i in range(len(l)):
        if l[i]==n:
            print("Found at index :", i)
            c+=1
    if c==0:
        print("Not found" )
    else:
        print(f'{n} is found {c} times')
    ch = input("Would you like to search for another element (y / n) ?: ")
  
a = [25 , 10.8 , 'Hyd' , True]
print("Index based for loop")
for i in range(len(a)):
    print(a[i],i)
print()

print("for each loop")
i=0
for x in a:
    print(x,i)
    i=i+1

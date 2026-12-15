def transpose(a):
    b = []
    for i in range(len(a[0])):
        c = []
        for j in range(len(a)):
            c.append(a[j][0])
            del a[j][0]
        b.append(c)
    for i in b:
        print(i)
a=eval(input("Enter matrix: "))
transpose(a)


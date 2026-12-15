def duplicate(a):
    b = ''
    s = set()

    for x in a:
        if x not in s:
            b = b + x
            s.add(x)

    print(b)
a = input("Enter a string: ")
duplicate(a)

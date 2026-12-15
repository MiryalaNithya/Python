'''
Print the total number of charecters in a string and frequency every charector in the string
'''
def frequency(s):
    l = []
    for i in s:
        if i not in l:
            l.append(i)

    print("Total characters:", len(s))

    for i in l:
        print(i, ":", s.count(i))


s = input("Enter a string: ")
frequency(s)
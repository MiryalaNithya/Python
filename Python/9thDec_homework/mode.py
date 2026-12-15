

def mode(a):
    max_count = 0
    mode = 0
    s = set(a)

    for i in s:
        if a.count(i) > max_count:
            max_count = a.count(i)
            mode = i

    return mode

a = eval(input('Enter List : '))
print('Mode : ', mode(a))
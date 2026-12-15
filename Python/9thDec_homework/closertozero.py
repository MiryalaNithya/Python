'''
Write  a  program  to  determine  elements  which  are  closer  to  zero

Array  :    [ 5  ,-5  , 0  , 7  , -7  , 3 , -3]
                 0        1       2      3      4      5     6

Which  elements  are  closer  to  zero ?  --->  [-3 , 3]
'''
def closer_to_zero(a):
    b = []
    for i in a:
        if i != 0:
            b.append(i)

    b.sort(key=abs)

    return b[:2]
# End of the function

a = eval(input("Enter a list of +ve and -ve elements: "))
res = closer_to_zero(a)
print(res)
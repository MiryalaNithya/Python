'''
Write  a  function  to  determine  all  the  list  elements  are  identical  or  not

1) Let  input  be  [25 , 25 , 25 , 25]
    What  is  the  output ?  ---> All  the  elements  are  identical
    How  many  elements  are  in  the  list ?  ---> 4
    How  many  times  is  first  element  repeated ?  ---> 4

2) Let  input  be  [10 , 10 , 20 ,  10]
    What  is  the  output ?  ---> All  the  elements  are  not  identical
    How  many  elements  are  in  the  list ?  ---> 4
    How  many  times  is  first  element  repeated ? ---> 3
'''
def identical(a):
    b = set(a)

    for i in b:
        if a.count(i) == len(a):
            return 'All the elements are identical'
        else:
            return 'All the elements are not identical'


a = eval(input('Enter a list: '))

print(identical(a))
print('Number of elements:', len(a))
print('First element repeated:', a.count(a[0]))
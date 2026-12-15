'''
Tricky  program
Write  a  function  to  remove  all  duplicate  elements  of  the  list  (Not  even  single  occurance) 
Let  input  be  [17 , 10 , 20 , 10 , 15 , 19 , 10 , 14 , 12 , 10 , 18 , 15 , 19 , 12 , 19]
What  is  the  output ?  ---> [17 , 20 , 14 , 18]

1) b = []

2) How  many  17's  are  in  the  list ?  --->   1
    How  many  10's  are  in  the  list ?  --->  4
    How  many  20's  are  in  the  list ?  --->  1
    How  many  15's  are  in  the  list ?  --->  2
    How  many  19's  are  in  the  list ?  --->   3
    How  many  14's  are  in  the  list ?  --->  1
    How  many  12's  are  in  the  list ?  --->  2
    How  many  18's  are  in  the  list ?  --->  1
'''
def remove_dup_element(a):
    b = []

    for i in a:
        if a.count(i) == 1:
            b.append(i)

    return b

a = list(map(int,input().split()))
b = remove_dup_element(a)
print('List without duplicate elements:', b)
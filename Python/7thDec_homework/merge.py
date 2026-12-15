'''
Write  a  function  to  merge  two  sorted  lists  to  produce  another  sorted  list

1) Assume  that  each  list  is  sorted

2) Do  not  use  sort()  method  (or)  sorted()  function

3)                          0     1     2      3     4
     List  'a'   --->  [10 , 20 , 30 ,  40 , 50]
     
	 List  'b'   --->  [5 , 12 , 20 , 37]
	                         0    1     2     3
	 List  'c' --->  [5 , 10 , 12 , 20 , 20 , 30 , 37 , 40 , 50]
'''
def merge(a, b):
    c = a + b

    for i in range(len(c)):
        for j in range(i + 1, len(c)):
            if c[i] > c[j]:
                c[i], c[j] = c[j], c[i]

    return c


a = list(map(int,input().split()))
b = list(map(int,input().split()))

print(merge(a, b))



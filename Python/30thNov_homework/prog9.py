'''
Write  a  function  to  concatenate  two  strings  separated  by  space  but  swap  first  two
characters  of  the  two  strings.
Assume  that  each  string  has  a   minimum  of  two  characters

Let  inputs  be  Java  and  Python
What  are  the  outputs ?  --->  Pyva<space>Jathon
'''
def  concat(a,b):
    s=a
    a=b[0:2]+a[2:]
    b=s[0:2]+b[2:]
    print(a,b,end='')
a=input("Enter a string: ")
b=input("Enter a string: ")
concat(a,b)
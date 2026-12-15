'''
Write  a  function  to  determine  sum  of  digits  of  the  number

What  is  the  sum  of  digits  for  9247 ?  --->  22
'''
def  sod(n):
    s=0
    a=str(n)
    for i in a:
        s+=int(i)
    return s
n=int(input("Enter a number"))
b=sod(n)
print(b)
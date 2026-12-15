'''
1) Write  a  function  to  determine  sum  of  the  digits  of  the  number  repeatedly  until  single  digit  number  is  obtained
     Input :  199
     Output :  1  becoz  sod(199) = 19 , sod(19) = 10 , sod(10) = 1
     Output  of  each  function  call  to  sod()  is  input  to  next  function  call  of  sod()
     Hint:  Reuse  sod()  function  defined  in  earlier  programs  but  do  not  rewrite
'''
from sumofdigit import sod

def repeatsod(s):
    while s > 9:
        s = sod(s)
    return s

n = int(input("Enter a number: "))
print(repeatsod(n))
'''
4) Write  a  program  to  print  all  perfect  numbers  between  1  and  n  and  how  many  are  they ?
    Import  perfect()  function  defined  in   previous  program  but  do  not  rewrite 
'''
from prog3 import perfect
def allperfect(n):
    for i in range(1,n+1):
        if perfect(i)== True:
            print(i)
n=int(input("Enter a number"))
allperfect(n)
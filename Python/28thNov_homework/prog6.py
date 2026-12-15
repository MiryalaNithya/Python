'''
6) Write  a  program  to  print  all  armstrong  numbers  between  1  and  1000  and  how  many  are  they ?
     Import  armstrong()  function  defined  in   previous  program  but  do  not  rewrite  
'''
from prog5 import armstrong
def allarmstrong(n):
    for i in range(1,n+1):
        if armstrong(i)==True:
            print(i)
            
n=int(input("Enter a number"))
allarmstrong(n)
        
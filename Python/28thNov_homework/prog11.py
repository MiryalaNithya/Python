'''
11) Write  functions  for  ncr  and  npr
     ncr  formula : n! / (r! * (n - r)!)
     npr  formula : n! / (n - r)!
     Hint:  Import  factorial()  function  defined  in  math  module
     Inputs :   5  and  2
     Outputs :  5 c 2 : 10
                      5 p 2 : 20
'''
from math import factorial
def ncr(n,r):
    b=factorial(n)//(factorial(r)*factorial(n-r))
    return b
def npr(n,r):
    b=factorial(n)//(factorial(n-r))
    return b
if __name__=="__main__":
    n=int(input("Enter n: "))
    r=int(input("Enter r: "))
    print(ncr(n,r))
    print(npr(n,r))
'''
(Home  work)
Repeat   previous  program  with  comprehension

Inputs :  3  and  4

Output :  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]
'''

def zero_list(m, n):
    a = [ [0] * n for i in range(m)]
    print(a)


m = int(input("Enter number of rows: "))
n = int(input("Enter number of columns: "))

zero_list(m, n)
'''
Write   a  program  to  initialize  a  nested  list  with  zeroes  without  comprehension

Let inputs  be  3  and  4
What  is  the  output ?  --->  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]

Hint:  Use  repetition  operator  *
'''

def zero_list(m, n):
    a = []
    for i in range(m):
        b = [0] * n
        a.append(b)
    print(a)


m = int(input("Enter number of rows: "))
n = int(input("Enter number of columns: "))

zero_list(m, n)

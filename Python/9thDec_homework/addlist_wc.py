'''
Write  a  program  to  add  two  lists  of  unequal  length  without  comprehension

Let  1st  list  be  [10 , 20 , 30 , 40 , 50 , 60 , 70]  and  2nd  list  be  [100 , 200 , 300 , 400]
What  is   the  result ?  --->  [10 + 100 , 20 + 200 , 30 + 300 , 40 + 400]
'''

def addlist(a,b):
    s=[ a[i]+b[i] for i in range(min(len(a),len(b))) ]
    print(s)
a=eval(input())
b=eval(input())
addlist(a,b)
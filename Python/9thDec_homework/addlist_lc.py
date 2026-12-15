'''
(Home  work)
Repeat   previous  program  with  comprehension

Input1 : [10 , 20 , 30 , 40 , 50 , 60 , 70]
Input2 :  [100 , 200 , 300 , 400]
Output :  [110 , 220 , 330 , 440]
'''
def addlist(a,b):
    s=[]
    for i in range(min(len(a),len(b))):
        k=a[i]+b[i]
        s.append(k)
    print(s)
a=eval(input())
b=eval(input())
addlist(a,b)
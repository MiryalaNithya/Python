#  Write   a  program  to  print  even  numbers  between  1  and  20  with  comprehension

def even(a):
    s=[]
    for i in range(a+1):
        if i%2==0:
            s.append(i)
    print(s)
a=int(input())
even(a)
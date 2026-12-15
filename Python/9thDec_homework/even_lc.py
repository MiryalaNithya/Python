'''
Repeat  previous  program  with  comprehension  and  without  using  if

Output: [Even  numbers  between  1  and  20]
'''

def even(a):
    s=[ i for i in range(a+1)  if i%2==0]
    print(s)
a=int(input())
even(a)
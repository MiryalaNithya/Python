'''
Write  a  program  to  print  those  squares  of  1 , 2 , 3 , 4 , ... 20  which  are  divisible   by  2  with  comprehension

What  is  the  output ?  --->  [4 , 16 , 36 , ... ,  400]
Repeat  previous  program  with  comprehension  and  without  using  if

'''

a=[x**2 for x in range(2,21,2)]
print(a)
'''
Tricky  program
Write  a  program  to  swap  values  of  any  two  objects  in  a  single  statement  without  using  3rd  reference

Let  'x'  be  25  and  'y'  be   'Hyd'
What  are  'x'  and  'y'  after  swap ?  --->  Hyd  and  25

Hint:  Swap  references  but  not  objects
'''

x = eval(input("Enter 1st input  : "))
y = eval(input("Enter 2nd input  : "))

print(F"Before swap :  x='{x}'   y='{y}'")

x,y=y,x

print(F"After swap  :  x='{x}'   y='{y}'")
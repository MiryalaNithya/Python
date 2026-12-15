'''
(Home  work)
Write  a  program  to  swap  values  of  two  objects  without  using  3rd  reference

Hint: One  multiplication  and  two  divisions

x = 25
y =  10
'''
x = eval(input("Enter 1st input  : "))
y = eval(input("Enter 2nd input  : "))

print(F"Before swap :  x='{x}'   y='{y}'")

x=x*y
y=x//y
x=x//y

print(F"After swap  :  x='{x}'   y='{y}'")
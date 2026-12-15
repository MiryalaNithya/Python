a = print('Hyd') , print('Sec') , print('Cyb')  # Hyd Sec Cyb
print(type(a))  # <class 'tuple'>
print(a)  # (None, None, None)
print(len(a))  # 3



#-----------------------

# Find outputs

print({10, 20} | {30, 20})  
# {10, 20, 30}  (Union of two sets; duplicates are removed)

print({10: 'Hyd', 20: 'Sec'} | {30: 'Cyb', 20: 'Vja'})  
# {10: 'Hyd', 20: 'Vja', 30: 'Cyb'}  (Dictionary merge; right-side value replaces the duplicate key)

#print(range(4) | range(5))  
# TypeError: unsupported operand type(s) for |: 'range' and 'range'

#print([10, 20] | [30, 20])  
# TypeError: unsupported operand type(s) for |: 'list' and 'list'


#------------------------

# Relational operators demo program (Home work)

print(9 >= 5)  # True
print(9 >= 9)  # True
print(9 >= 12)  # False

print(6 <= 8)  # True
print(6 <= 6)  # True
print(6 <= 4)  # False

print(9 != 7)  # True
print(6 == 8)  # False

print(True > False)  # True

print(3 + 4j == 3 + 4j)  # True
print(3 + 4j == 5 + 6j)  # False
print(3 + 4j != 5 + 6j)  # True

print(10 == 10.0)  # True

#print(3 + 4j > 3 + 4j)  # TypeError


'''
Can  complex  numbers   be  compared ?   --->  Yes  with  ==  and  !=  but  not  with  > , <  , >=  and  <=
'''


#-----------------------

# Find outputs (Home work)

print('Rama' > 'Rajesh')  # True  ('m' > 'j')

print('Rama' < 'Sita')  # True  ('R' < 'S')

print('Hyd' == 'Hyd')  # True

print('Rama' <= 'Ramana')  # True  ('Rama' is shorter)

print('Rama  Rao' >= 'Rama')  # True  (First 4 characters are equal)

print('Hyd' != 'Sec')  # True

print('HYD' < 'hyd')  # True  ('H' < 'h')

#----------------------------------------

# Chaining relational operators (Home work)

print(10 < 20 < 30)  # True
# 10 < 20 is True and 20 < 30 is True

print(10 >= 20 < 30)  # False
# 10 >= 20 is False and 20 < 30 is True

print(10 < 20 > 30)  # False
# 10 < 20 is True and 20 > 30 is False

print(1 < 2 < 3 < 4)  # True
# All conditions are True

print(1 < 2 > 3 > 1)  # False
# 1 < 2 is True, 2 > 3 is False and 3 > 1 is True

print(4 > 3 >= 3 > 2)  # True
# 4 > 3 is True, 3 >= 3 is True and 3 > 2 is True


#-----------------------------

# and operator demo program

print(True and False)  # False
print(False and True)  # False
print(False and False)  # False
print(True and True)  # True

print(10 and 20)  # 20
print(0 and 20)  # 0
print(-25 and 0)  # 0
print('' and 25)  # ''
print(6j and 'Hyd')  # Hyd
print(0j and 'Sec')  # 0j
print('Hyd' and 10.8)  # 10.8
print(10 and 20 and 30)  # 30

'''
and operator
----------------

1) When is the result of and operator False?
   ---> When at least one operand is False.

   When is the result of and operator True?
   ---> When both operands are True.

2) What is the result of op1 and op2 when op1 is True?
   ---> op2

   What is the result of op1 and op2 when op1 is False?
   ---> op1

3) Is 0 True or False?
   ---> False

   What about non-zero numbers?
   ---> True

4) Is '' True or False?
   ---> False due to empty string.

   What about non-empty strings?
   ---> True

5) What is 0j?
   ---> False due to zero real and imaginary parts.

   What is 4j?
   ---> True due to non-zero imaginary part.

   What is 3 + 0j?
   ---> True due to non-zero real part.

6) What is the result of 10 and 20 and 30?
   ---> 30

   Explanation:
   10 and 20 gives 20.
   20 and 30 gives 30.
'''


#--------------------------------------
# or operator demo program

print(True or False)  # True
print(False or True)  # True
print(True or True)  # True
print(False or False)  # False

print(10 or 20)  # 10
print(0 or 20)  # 20
print(-25 or 0)  # -25
print('' or 35)  # 35
print(6j or 'Hyd')  # 6j
print(0.0 or 3 + 4j)  # (3+4j)
print('Hyd' or 10.8)  # Hyd


'''
or operator
--------------

1) When is the result of or operator True?
   ---> When at least one operand is True.

   When is the result of or operator False?
   ---> When both operands are False.

2) What is the result of op1 or op2 when op1 is False?
   ---> op2

   What is the result of op1 or op2 when op1 is True?
   ---> op1

3) and and or operators are opposite in their behaviour.

4) The or operator returns one of its operands, not necessarily
   True or False.

5) If the first operand is True (truthy):
   ---> Returns the first operand.

   If the first operand is False (falsy):
   ---> Returns the second operand.
'''

#-----------------


# not operator demo program

print(not True)  # False
print(not False)  # True
print(not 25)  # False
print(not 0)  # True
print(not 'Hyd')  # False
print(not '')  # True
print(not -10)  # False
print(not not 'Hyd')  # True


'''
not operator
----------------

1) What does the not operator do?
   ---> It performs logical negation (complement operation).

2) Is not a unary operator?
   ---> Yes, because it has a single operand.

   What about and, or?
   ---> Binary operators because they operate on two operands.

3) What is the associativity of unary operators?
   ---> Right to Left.

   What is the associativity of binary operators?
   ---> Left to Right, except ** (exponentiation).

4) What is the result of not True?
   ---> False

   What is the result of not False?
   ---> True

5) What happens when not is applied to a non-zero number?
   ---> False

   What happens when not is applied to zero?
   ---> True

6) What happens when not is applied to a non-empty string?
   ---> False

   What happens when not is applied to an empty string?
   ---> True
'''

#----------------------------

# Tricky program
# Find outputs (Home work)

i = 10
i = not i > 14
print(i)  # True

print(not(6 < 4 or 9 >= 5 and 6 != 6))  # True


#---------------

# Assignment operators demo program (Home work)

a = 25
print(a)  # 25

b = a
print(b)  # 25

print(a is b)  # True

x = 4
y = 5
z = x + y * 6
print(z)  # 34

#25 = a  # SyntaxError: cannot assign to literal

#a + b = x + y  # SyntaxError: cannot assign to expression


#--------------

# Find outputs (Home work)

a = b = c = 25
print(id(a))  # Same memory address
print(id(b))  # Same memory address
print(id(c))  # Same memory address
print(a, b, c)  # 25 25 25


#---------------

# Multiple Assignment (Home work)

x, y, z = 25, 10.8, 'Hyd'
print(x)  # 25
print(y)  # 10.8
print(z)  # Hyd

#--------------
# Find outputs (Home work)

a, b, c = 3, 4, 5
print(a, id(a))  # 3 and identity of integer object 3

a *= b + c
print(a, id(a))  # 27 and identity of integer object 27

#--------------

# Find outputs (Home work)

a = 3
print(a, id(a))  # 3 and identity of integer object 3

a **= 4
print(a, id(a))  # 81 and identity of integer object 81
#---------------

# Tricky program
# Find outputs

a = [10, 20, 30]
b = [40, 50, 60]
print(a, id(a))  # [10, 20, 30] and identity of list a

a += b
print(a, id(a))  # [10, 20, 30, 40, 50, 60] and same identity as before

#------------------

# Tricky program
# Find outputs

a = [10, 20, 30]
b = [40, 50, 60]
print(a, id(a))  # [10, 20, 30] and identity of list a

a = a + b
print(a, id(a))  # [10, 20, 30, 40, 50, 60] and a new identity

#-----------------------

# Tricky program
# Find outputs

a = (10, 20, 30)
b = (40, 50, 60)
print(a, id(a))  # (10, 20, 30) and identity of tuple a

a += b
print(a, id(a))  # (10, 20, 30, 40, 50, 60) and a new identity

#-------------------------
# Tricky program
# Find outputs

a = (10, 20, 30)
b = (40, 50, 60)
print(a, id(a))  # (10, 20, 30) and identity of tuple a

a = a + b
print(a, id(a))  # (10, 20, 30, 40, 50, 60) and a new identity

#--------------
# Identity operators demo program

a = 25
b = 25

print(a is b)  # True
print(a is not b)  # False
print(a == b)  # True
#-----------

# Find outputs (Home work)

a = 25
b = 25.0

print(a is b)      # False
print(a is not b)  # True
print(a == b)      # True

#---------------
# Find outputs (Home work)

a = 'Hyd'
b = 'Hyd'
print(a is b)      # True (String interning)
print(a is not b)  # False
print(a == b)      # True

print()

x = [1, 2, 3, 4]
y = [1, 2, 3, 4]
print(x is y)      # False (Two different list objects)
print(x is not y)  # True
print(x == y)      # True (Same elements)

print()

m = (1, 2, 3, 4)
n = (1, 2, 3, 4)
print(m is n)      # True (May be True due to tuple optimization)
print(m is not n)  # False
print(m == n)      # True

#-----------
# Find outputs (Home work)

x = [1, 2, 3, 4]
y = [1, 2, 4, 3]
print(x == y)  # False (List elements are in different order)

a = (4, 1, 3, 2)
b = (4, 2, 3, 1)
print(a == b)  # False (Tuple elements are in different order)

p = {1, 2, 3, 4}
q = {4, 1, 3, 2}
print(p == q)  # True (Set order does not matter)

m = range(5)
n = range(5)
print(m == n)  # True (Both ranges contain the same sequence of numbers)

#--------------

# Find outputs (Home work)

a = [10, 20, 30]
b = (10, 20, 30)

print(a is b)  # False
print(a == b)  # False

#----------------
# Membership operators demo program (Home work)

list = [10, 20, 15, 12, 18]

print(15 in list)      # True
print(19 in list)      # False
print(14 not in list)  # True
print(15 not in list)  # False

s = 'Hyd is green city'

print('is' in s)       # True
print('was' in s)      # False
print('g' in s)        # True
print('z' in s)        # False
print(' ' in s)       # True
print('gre' in s)      # True
print('yd i' in s)     # True
print('' in s)         # True
print('' not in s)     # False

#-----------

# ++ and -- operators demo program

a = 25

print(++a)   # 25  (+(+a) = +25 = 25)

#print(a++)   # SyntaxError: invalid syntax

print(a++1)  # SyntaxError: invalid syntax

print(--a)   # 25  (-(-a) = +a = 25)

#print(a--)   # SyntaxError: invalid syntax

print(a--1)  # SyntaxError: invalid syntax

print(-a)    # -25

print(+-a)   # -25

print(-+a)   # -25

#------------------

# Semicolon demo program

print('One');  # One
print('Two');  # Two
print('Three');  # Three

print('Hyd'); print('Sec'); print('Cyb')  # Hyd Sec Cyb (printed on separate lines)

#---------------------
# pow() function demo program

import math

print(math.pow(2, 3))  # 8.0
print(math.pow(-2, -3))  # -0.125
print(math.pow(10, -2))  # 0.01
print(math.pow(4, math.pow(3, 2)))  # 262144.0

'''
pow() function
-----------------

1) What does math.pow(a, b) do?
   ---> Returns a raised to the power b (a ** b).

2) What is the result of math.pow(5, 2)?
   ---> 25.0, but not 25.

3) What is the return type of math.pow()?
   ---> float.

4) Where is math.pow() defined?
   ---> In the math module.

5) What are the two ways to obtain a power?
   ---> a ** b
   ---> math.pow(a, b)

6) How to call a function of a module?
   ---> module.function(arguments)

7) Can a module be used without importing it?
   ---> No, it must be imported first.

8) What is the prerequisite to use a module?
   ---> Import the module using the import statement.
   
9) pow(a , pow(b , c))
    What  is  a  nested  call ?  --->  A  function  call  inside  another  function  call					
    Which  call  is  executed  first ?  --->	Inner  call  is  executed  before  outer  call
    What  is  the  result  ?  ---> a ^ b ^ c	

10) math . pow(a , b , c)
      Is  it  valid ?  ---> No  becoz  pow()  function  expects  2-args  but  3-args  are  passed
'''


#------------------


# sqrt() function demo program

import math

print(math.sqrt(25))  # 5.0
print(math.sqrt(10))  # 3.1622776601683795
print(math.sqrt(6.25))  # 2.5
print(math.sqrt(True))  # 1.0
#print(math.sqrt(3+4j))  # TypeError: must be real number, not complex
print(math.sqrt(math.sqrt(256)))  # 4.0
print(math.sqrt(math.pow(3, 4)))  # 9.0
#print(math.sqrt(-16))  # ValueError: math domain error
#print(sqrt(49))  # NameError: name 'sqrt' is not defined

'''
sqrt() function
-------------------

1) What does sqrt(x) do?
   ---> Returns the square root of x.

2) What is the result of math.sqrt(9)?
   ---> 3.0, but not 3.

3) What is the return type of math.sqrt()?
   ---> float.

4) Where is sqrt() function defined?
   ---> In the math module.

5) math.sqrt(x)
   ---> Python searches for sqrt() inside the math module.

6) sqrt(x)
   ---> Python searches for sqrt() in the current namespace.

7) Can math.sqrt() accept complex numbers?
   ---> No.

8) What happens when a negative number is passed?
   ---> ValueError: math domain error.

9) How can sqrt() be called without writing math?
   ---> Use: from math import sqrt


sqrt()  function
-------------------
1) What  does  sqrt(x)  do ?  ---> Returns  square  root  of  'x'

2) What  is  the  result  of  sqrt(9) ?  ---> 3.0  but  not  3

3) In  other  words,  sqrt()  function  returns  float  result

4) Where  is  sqrt()  function  defined ?  --->  In  math  module

5) math . sqrt(x)
    Where  is  sqrt()  function  searched ?  ---> In  math  module

6) sqrt(x)
    Where  is   sqrt()  function  searched ? ---> In  current  module  (or)  program

7) Can  sqrt(-ve  value)  be  determined ?  --->  No  and  it  leads  to  error

8) math . sqrt(math . pow(x , y));
    Which  function  is  executed  first ? ---> Inner  function  is  executed  before  outer  function
'''


#---------------
# fabs() function demo program

import math

print(math.fabs(-10))   # 10.0
print(math.fabs(-25.6)) # 25.6
print(math.fabs(20))    # 20.0
print(math.fabs(35.8))  # 35.8
#print(fabs(-25))        # NameError: name 'fabs' is not defined

'''
fabs()  function
-------------------
1) What  does  fabs(-ve  value)  do ?  --->  Returns  +ve   value
    What  does  fabs(+ve  value)  do ?  ---> Returns  same  value

2) What  is  the  result  of  fabs(integer (or) float)  ---> Always  float  irrespective  of  the  argument

3) Where  is  fabs()  function  defined ?  --->  In  math  module
'''

#-------------------

# floor()  and  ceil()  functions  demo  program
import  math
print(math . floor(10.8))  #  10
print(math . ceil(10.8))  #  11
print(math . floor(25.0)) # 25
print(math . ceil(25.0))  #25 
print(math . floor(-3.5)) #-4
print(math . ceil(-3.5)) #-3
print(math . floor(-9.0)) # -9
print(math . ceil(-9.0)) #-9
print(math . floor(25.1)) #25
print(math . ceil(25.1)) #26
#print(floor(3.5)) 
#print(ceil(3.5)) 


'''
floor()  and  ceil()  functions
--------------------------------
1) What  does  floor(x)  do ?  ---> Returns  nearest  previous  integer  of  'x'

2) What  does  ceil(x)  do ?  --->  Returns  nearest  next  integer  of  'x'

3) Where  are   floor()  and  ceil()  functions  defined ?  ---> In  math  module
'''

#--------------

# exp() function demo program

import math

print(math.exp(1))   # 2.718281828459045
print(math.exp(2))   # 7.38905609893065
print(math.exp(0))   # 1.0
print(math.exp(-2))  # 0.1353352832366127

'''
exp()  function
-----------------
1) What  does  exp(x)  do ?  ---> Returns  e ^  x

2) What  is  the  value  of  'e' ?  --->  2.71828
'''
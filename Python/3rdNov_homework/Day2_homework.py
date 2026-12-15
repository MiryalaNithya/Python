a = 0O6247
print(a)         #   3239     
print(type(a))   #   <class 'int'>
print(id(a))     #   Address of a
b = 0o6247
print(id(b))     #   Address of b
print(b)		 #   3239
c = 3239
print(c)		 #  3239
print(id(c)) 	 # Address of c 
#print(0o9248)	 # Error (octal has 0 to 8)


#----------------------------------
# Find  outputs  (Home  work)
a = 0XA7B9
print(a)         # 42937
print(type(a))	 # <class 'int'>
b = 0xBEEF
print(b) 		 # 48879
#print(A7B9)  	 # Error
print('A7B9')	 # A7B9
#print(0XBEER)	 # Error
#print(0XHYD)	 # Error
#print(0xA7G9B)	 # Error

#---------------------------------

a = 9248
print(a)       #9248
print(type(a)) #<class 'int'>

#----------------------------------
#  Find  outputs  (Home  work)
a = "Rama Rao"
print(a)       #Rama Rao
print(type(a)) #<class 'str'>
print(id(a))   # Address of a 
b = 'Hyd'
print(b)       # Hyd
c = '''Hyd is green city.
Hyd is hitec city.
Hyd is beautiful city.'''
print(c) 
"""Hyd is green city.
     Hyd is hitec city.
     Hyd is beautiful city."""

#--------------------------------

# Index   demo  program  (Home  work)
a = 'Hyd'
print("How  to  print  'H'  of  object  'a'")#a[0]
print("How  to  print  'y'  of  object  'a'")#a[1]
print("How  to  print  'd'  of  object  'a'")#a[2]
#print(a[3])								   #Error
print("How  to  print  'd'  of  object  'a'")#a[-1]
print("How  to  print  'y'  of  object  'a'")#a[-2]
print("How  to  print  'H'  of  object  'a'")#a[-3]
#print(a[-4])                               #Error
print(a[0] ==  a[-3])					   #True
#a[2] = 'c'								   #Error
#print(25[0])  							   #Error
print('25'[0])							   #2
#print(True[1])							   #Error
print('True'[1])						   #r

#-------------------------------------------
#  Find  outputs  (Home work)
a = 'Hyd'
print(a * 3)       # HydHydHyd
print(a * 2)       # HydHyd
print(a * 1)       # Hyd
print(a * 0)       # empty
print(a * -1)      # empty
print(25 * 3)      # 75
print('25' * 3)    # 252525
#print('25' * 4.0)  # Error
print(3 * 'Hyd')   # HydHydHyd
print('25' * True) # 25

#---------------------------------------------

#Tricky  program

#Find  outputs  (Home work)

a = 'Hyd'
print(a , id(a))   			#Hyd 2010715422656
a = a * 3  #  Is  it  valid 
print(a , id(a))            #HydHydHyd 2010726811248

#----------------------------------------------
# len()  function  (Home  work)
print(len('Hyd'))        #3
print(len('Rama Rao'))   #8
print(len('9247'))       #4
print(len(''))           #0
print(len(' '))          #1
#print(len(689))          #Error
#------------------------------------------------
# Find  outputs  (Home  work)
a = """"Hyd""" 
print(a)			#Hyd
print(len(a))		#4
print(a[0])			#"
#print("""Hyd"""")	#Error
b = """""Hyd"""     #
print(b)			#""Hyd
print(len(b))		#5
#---------------------------------------------
# Find  outputs
a = 'Sankar Dayal Sarma'
print(a[7 : 12]) # Dayal   ----> String  from  indexes 7 to 11 in steps of 1
print(a[7 : ])   #Dayal Sarma ----> String  from  indexes 7 to 17 in steps of 1
print(a[ : 6])   #Sankar      ----> String  from  indexes 0 to 5 in steps of 1
print(a[ : ])    #  a[0 : 18 : 1]  --->  String  from  indexes  0  to  17  in  steps  of  1  i.e. Sankar Dayal Sarma
print(a[:  : ])  #Sankar Dayal Sarma ----> String  from  indexes to in steps of 
print(a[1 : 10 : 2]) # akrDy         ----> String  from  indexes to in steps of 
print(a[0 : : 2])    # Sna aa am	 ----> String  from  indexes to in steps of 
print(a[1 : : 2])    # akrDylSra	 ----> String  from  indexes to in steps of 
print(a[-5 : -1])    # Sarm			----> String  from  indexes to in steps of 
print(a[::-1]) 		 # amraS layaD raknaS ----> String  from  indexes to in steps of 
print(a[-1:-5:-1]) 	 # amra				----> String  from  indexes to in steps of 
print(a[ : : -2]) #  a[-1 : -19 : -2]  --->  String  from  indexes  -1  to   -18  in  steps  of  -2   i.e. arSlyDrka
print(a[3 : -3])  # kar Dayal Sa		----> String  from  indexes to in steps of 
print(a[2 : -5])  # nkar Dayal			----> String  from  indexes to in steps of 
print(a[-1:-5])   # <empty>				----> String  from  indexes to in steps of 
print(a[3 : 3])   # <empty>	



print(a[::])       # Sankar Dayal Sarma  ---> String from beginning to end in steps of 1

print(a[1:10:2])   # akarD               ---> String from index 1 to 9 in steps of 2

print(a[0::2])     # Sna aa am           ---> String from index 0 to end in steps of 2

print(a[1::2])     # akrDylSra           ---> String from index 1 to end in steps of 2

print(a[-5:-1])    # arma                ---> String from index -5 to -2 in steps of 1

print(a[::-1])     # amraS layaD raknaS  ---> String from end to beginning in steps of -1

print(a[-1:-5:-1]) # amra                ---> String from index -1 to -4 in steps of -1

print(a[::-2])     # arSlyDrka           ---> String from index -1 to -18 in steps of -2

print(a[3:-3])     # kar Dayal Sa        ---> String from index 3 to -4 in steps of 1

print(a[2:-5])     # nkar Dayal          ---> String from index 2 to -6 in steps of 1

print(a[-1:-5])    #                     ---> Empty string (no output)

print(a[3:3])      #                     ---> Empty string (no output)

#   0      1      2      3      4       5       6           7       8       9     10     11     12           13     14       15      16     17
#   S      a      n      k      a       r                    D       a       y      a       l                     S       a         r       m       a
#  -18   -17   -16   -15    -14   -13    -12        -11     -10    -9     -8    -7      -6          -5      -4       -3      -2      -1

#----------------------------------------------------------------------

#  Find  outputs  (Home  work)
a =  'A'
#print(a[1]) #Error
print(a[1:])#<empty>

#----------------------------------------------------------------

# int()  function  demo  program
print(int(10.8))  #   10
print(int(True))  #  1
print(int(False)) #0
print(int('25'))  #25
print(int('0075'))#75
print(int(0B11010))#26
print(0B11010)    #26
print(int(0O6247))#3239
print(0O6247)	  # 3239
print(int(0XA7B9))#42937
print(0XA7B9)	  #42937
#print(int(3 + 4j))#Error
#print(int('25.4'))#Error
#print(int('Ten')) #Error



#int()  function

# What  does  int(x)  do  ?  --->  Converts  object  'x'  to  integer

#--------------------------------------------------------

# float()  function  demo  program
print(float(25))  #  25.0
print(float(True))  #1.0
print(float(False)) #0.0
print(float('92'))	#92.0
print(float('36.4'))#36.4
print(float('0075'))  #  75.0
print(float(0B1010101))#85.0
print(float(0O6247)) #3239.0
print(float(0XA7B9)) #42937.0
#print(float(3 + 4j)) #Error
#print(float('Ten'))  #Error



#float()   function
#--------------------
# What  does  float(x)  do  ?  ---> Converts  object  'x'  to  float

#---------------------------------------------------------------------

# complex()  function  demo  program
print(complex(3 , 4))      # (3+4j)   
print(complex(0 , 4))      # 4j
print(complex(3))          # (3+0j) 
print(complex(3.8 , 4.6))  #(3.8+4.6j)
print(complex(3.8))        #(3.8+0j)
print(complex(3 , 4.5))    #(3+4.5j)
print(complex(True , False))#(1+0j)
print(complex(True))		#(1+0j)
print(complex(False)) 		#0j
print(complex(True , 4))	#(1+4j)
print(complex('3'))			#(3+0j)
print(complex('3.8'))		#(3.8+0j)
#print(complex(3 , '4'))  	#Error
#print(complex('3' , 4))  	#Error
#print(complex('3' , '4')) 	#Error
#print(complex('Ten'))		#Error
print(complex(0))			#0j
#--------------------------------------------------------------
#  bool()  function  demo  program
print(bool(0))          # False
print(bool(10))         # True
print(bool(-25))        # True
print(bool(0.0))        # False
print(bool(0.1))        # True
print(bool(0 + 0j))     # False
print(bool(10 + 20j))   # True
print(bool(-15j))       # True
print(bool('False'))    # True
print(bool(''))         # False
print(bool('Hyd'))      # True
print(bool(' '))        # True
print(bool('True'))     # True




"""bool()  function
------------------
1) What  does  bool(x)  do  ?  ---> Converts  object  'x'  to  True / False

2) Is  0  True  (or)  False ? ---> False
    What  about  non-zero ?  ---> True

3) Is  ''(i.e.  Empty  string)  True  (or) False ?  ---> False
    What  about  non-empty  string ?  --->	 True

4) When  is  x + yj  treated  as  False ?  ---> When  both  'x'  and  'y'  are  zeroes
     When  is  x + yj  treated  as  True ?  --->  When  either  'x'  is   non-zero  (or)  'y'  is  non-zero
"""



# str()  function  demo  program
print(str(25))       # '25'
print(str(10.8))     # '10.8'
print(str(3 + 4j))   # '(3+4j)'
print(str(True))     # 'True'
print(str(False))    # 'False'
print(str(None))     # 'None'


"""
str()  function
-----------------
What  does  str(x)  do ?  ---> Converts  object  'x'  to  string


-----------------------------------------------------
"""

# oct()  function  demo  program
print(oct(195))           # 0o303
print(oct(0B10101110010)) # 0o2562
print(oct(0xA7B9))        # 0o123671







'''
oct()  function
-----------------
1) What  does  oct(x)  do ?  --->  Converts  object  'x'  to  octal  number  where
								                    'x'  can  be  binary / decimal / hexa-decimal  number
													
-------------------------------------------------------------------
'''
# hex()  function  demo  program
print(hex(25))             # 0x19
print(hex(0B10101111010111)) # 0x2bd7
print(hex(0O6247))          # 0xca7







'''
hex()  function
------------------
1) What  does  hex(x)  do ?  --->  Converts  object  'x'  to  hexa-decimal  number  where
								                     'x'  can  be  binary / decimal / octal  number
--------------------------------------------------													---------------------------------------------------------------
	
'''    
# Find  outputs    (Home  work)
a = range(10, 50, 5)

print(type(a))             # <class 'range'>
print(a)                   # range(10, 50, 5)
print(*a)                  # 10 15 20 25 30 35 40 45
print(id(a))               # Some integer value (varies)
print(len(a))              # 8
print(*a[2:7], sep=' , ')  # 20 , 25 , 30 , 35 , 40
print(*a[::-1])            # 45 40 35 30 25 20 15 10
#a[4] = 32                  # TypeError
#print(a * 2)               # Not executed												

#--------------------------------------------------
#  Find  outputs  (Home  work)
a = range(10, 20)
print(*a, sep=',')       # 10,11,12,13,14,15,16,17,18,19

b = range(5)
print(*b)                # 0 1 2 3 4

c = range(10, 1, -1)
print(*c, sep='...')     # 10...9...8...7...6...5...4...3...2

d = range(-10, 0)
print(*d)                # -10 -9 -8 -7 -6 -5 -4 -3 -2 -1

e = range(-10)
print(*e)                # No output (empty range)

f = range(2, 2)
print(*f)                # No output (empty range)

#g = range(10, 11, 0.1)   # TypeError: float cannot be interpreted as an integer

#h = range('A', 'F')      # TypeError: str cannot be interpreted as an integer
#----------------------------------------------------
#  Find  outputs  (Home  work)
r = range(10, 17, 3)
a, b, c = r
print(a, b, c)       # 10 13 16

r = range(3)         # 0, 1, 2
#x, y = r             # ValueError: too many values to unpack (expected 2)

#p, q, r, s = r       # ValueError: not enough values to unpack (expected 4, got 3)

#a, b, c = *r         # SyntaxError: can't use starred expression here

m = r                # Both m and r refer to the same object

print(id(r))         # Some integer value
print(id(m))         # Same integer value as id(r)



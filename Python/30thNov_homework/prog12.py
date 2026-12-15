'''
Write  a  function  to  merge  two  strings  to  form  a  new  string

1) Let  inputs  be    HYD   and   VAMSI
   What  is  the  output  ?  --->  HVYADMSI

             0     1    2
a  --->   H     Y    D

              0    1     2     3    4
b  --->    V    A    M    S    I


i       a[i]        b[i]          c
--------------------------------------------------------
                                    ''
0      'H'         'V'         '' + 'H' + 'V' =  'HV'      									

1      'Y'         'A'         'HV' + 'Y' + 'A' =  'HVYA'      									

2      'D'         'M'         'HVYA' + 'D' + 'M' =  'HVYADM'      									
--------------------------------------------------------
Concatenate  remainging  characters   of  the  other  string  to  object  'c'
What  is  the  final  result ?  --->  'HVYADMSI'
'''

def merge(a, b):
    c = ''

    for i in range(min(len(a), len(b))):
        c = c + a[i] + b[i]

    for i in range(min(len(a), len(b)), max(len(a), len(b))):
        if len(a) > len(b):
            c = c + a[i]
        else:
            c = c + b[i]

    print(c)


a = input("Enter first string: ")
b = input("Enter second string: ")
merge(a, b)
	
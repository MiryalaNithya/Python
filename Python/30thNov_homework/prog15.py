'''
Input : A4M3Z5D2

Output :  AEMPZ_DF

 0     1     2     3    4    5    6     7
 A    4     M    3    Z    5    D     2


Iteration        i       a[i]      a[i + 1]         out
--------------------------------------------------------------------------------
                                                             ''
     
	 1               0        'A'         '4'           '' + 'A' + 'E' = 'AE'
     
	 2              2        'M'         '3'           'AE' + 'M' + 'P' = 'AEMP'
	 
	 3              4        'Z'         '5'           'AEMP' + 'Z' + '' = 'AEMPZ'
	 
	 4              6        'D'         '2'           'AEMPZ_' + 'D' + 'F' = 'AEMPZ_DF'                                                             
-----------------------------------------------------------------------------------
Hint: Use  chr()  and  ord()  functions
'''
def next(a):
    s = ''
    for i in range(0, len(a), 2):
        s += a[i]
        s += chr(ord(a[i]) + int(a[i+1])) if ord(a[i]) + int(a[i+1]) <= 90 else '_'
    return s

a = input("Enter a string: ")
b = next(a)
print(b)
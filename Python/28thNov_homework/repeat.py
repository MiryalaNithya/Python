'''
Input :    A   4   B   3   C   2   $   5
               0   1    2   3   4   5   6   7

Output :  AAAABBBCC$$$$$

1) What  is  the  result  of  'A' * 4  ?  ---> 'AAAA'

2)  i        a[i]       a[i + 1]          out
   -------------------------------------------------------
                                               ''
    0        'A'         '4'			   '' + 'A' * 4 = 'AAAA'								   
    
	2        'B'         '3'			   'AAAA' + 'B' * 3 = 'AAAABBB'								   
	
	4        'C'         '2'			   'AAAABBB' + 'C' * 2 = 'AAAABBBCC'
	
	6        '$'         '5'			   'AAAABBBCC' + '$' * 5 = 'AAAABBBCC$$$$$'
   -------------------------------------------------------
What  is  the  difference  between  a[i]   and  a[i + 1] ?  --->  a[i]  is  ith  char  of  string 
																										and 
																								a[i + 1]  is  (i + 1)th  char  of  string
'''
def repeat(s):
    for i in range(0, len(s), 2):
        b = s[i] * int(s[i+1])
        print(b,end='')

s = input("Enter: ")
repeat(s)
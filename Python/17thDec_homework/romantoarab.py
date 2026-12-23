'''
Write  a  program  to  convert  roman  number  to  arabic  number
 
1) Input :  VIII
    Reverse  input : IIIV
    prev = 5
    sum = 0 + 1 + 1 + 1 + 5 = 8
	Output : 8

2) Input :  IX   
    Reverse  input : XI
	prev = 1
	sum = 0 + 10 - 1 = 9
	Output : 9

3) Input : MCMXCIV
    Reverse  input :  VICXMCM
	prev = 1000
	sum = 0  + 5 - 1 + 100 - 10 + 1000 - 100 + 1000 = 1994
	Output : 1994
	
4) What  should  be  done  if  the  value  of  char  is >=  prev ?  --->  Add  value  of  char  to sum
                                                                                                                    and
																										   store  value  of  the  char  in prev																													

5) What  should  be  done  if  the  value  of  char  is <  prev ?  --->  Subtract  value  of  char  from  sum
                                                                                                                   and
																										 store  value  of  the  char  in prev																																																							   
'''

def roman_arabic(roman):

    d = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    sum = 0
    prev = 0

    for ch in roman[::-1]:
        value = d[ch]

        if value >= prev:
            sum = sum + value
        else:
            sum = sum - value

        prev = value

    return sum
s = input('Enter Roman number: ')
result = roman_arabic(s)
print('Arabic number:', result)

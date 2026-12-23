'''
Write  a  program  to  convert  arabic  number  to   roman

1000 - M
900 -  CM
500 - D
400 - CD
100 - C
90 - XC
50 - L
40 - XL
10 - X
9 - IX
5 - V
4 - IV
1 - I

Input :  3878
Output : MMMDCCCLXXVIII
	

1) str = ''	 
    n = 3878

2) x = 3878 // 1000 = 3
	str = '' + 'M' * 3 = 'MMM'
	n = 3878 % 1000 = 878
	
3) x = 878 // 900  = 0
	str = 'MMM' + 'CM' * 0 = 'MMM'
	n = 878 % 900 =  878
 
4) x = 878 // 500 = 	1
    str =  'MMM' * 'D' * 1 = 'MMMD'
	n = 878 % 500 = 378
'''

def arabic_roman(n):
    roman = ''
    
    values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    symbols = ['M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I']

    for i in range(len(values)):
        x = n // values[i]
        roman = roman + symbols[i] * x
        n = n % values[i]

    return roman


n = int(input('Enter Arabic number: '))

result = arabic_roman(n)

print('Roman number:', result)

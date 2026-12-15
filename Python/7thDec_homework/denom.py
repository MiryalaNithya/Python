'''
Write  a  function  to  print  number  of  500's , 200's , 100's , 50's , 20's , 10's , 5's ,  2's ,  1's   in  a  number

Let  input  be  2628
What  are  the  results ?  --->  500 - 5
											     100 - 1
											     20 - 1
											     5 - 1
											     2 - 1
											     1 - 1
		                       
1) Output  List --->   [5 , 0  , 1 , 0 ]
		              	     
2) Let  input  be  2628
    What  is  the  result  of  2628 // 500 ?  --->  5
    What  is  the  result  of  2628 % 500  ?  ---> 128
    What  is  the  result  of  128 // 200 ?  --->  0
    What  is  the  result  of  128 % 200 ?  ---> 128	
    What  is  the  result  of  128 // 100 ?  --->  1	
    What  is  the  result  of  128 % 100 ?  ---> 28	
    What  is  the  result  of  28 // 50 ?  ---> 0	
    What  is  the  result  of  28 % 50 ?  ---> 28	
    and  so  on
'''
def denom(n):
    b = []

    for i in a:
        b.append(n // i)
        n = n % i

    return b
# End of the function


a = [500, 200, 100, 50, 20, 10, 5, 2, 1]

n = int(input('Enter a number: '))

b = denom(n)

print('Denominations:', a)
print('Number of notes:', b)
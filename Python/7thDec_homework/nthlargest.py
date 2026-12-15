'''
Write  a  function  to  return  n-th  largest  element   of   a   list

Let  list  be  [10 , 20 , 30 , 25 , 40 , 35 , 12 , 5]

Let  'n'  be  3  (3rd  largest)

What  is  the  output ?  --->  30


Iteration       Largest  element      Input  list
-----------------------------------------------------
       1                40                 [10 , 20 , 30 , 25 , 35 , 12 , 5]
       
	   2                35                 [10 , 20 , 30 , 25 , 12 , 5]
	   
	   3                30                 [10 , 20 , 25 , 12 , 5]
'''
def nth_largest(a, n):
    b = a.copy()

    if n > len(b) or n <= 0:
        return 'Nth largest element does not exist'

    for i in range(n):
        largest = max(b)
        b.remove(largest)

    return largest
# End of the function


a = list(map(int,input().split()))

while True:
    n = int(input('Enter value of n: '))
    print(n, 'largest element:', nth_largest(a, n))

    ch = input('Do you need another largest element (y/n)? : ')
    if ch in 'Nn':
        break
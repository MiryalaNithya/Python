'''
Write  a  function  to  sort a  list  without  using  sorted()  function  and  sort()  method

Let  input  be  [10 , 20 , 15 , 18 , 5]

What  is  the  output ?  ---> []


Iteration   Smallest  element     new  list                               Input  List
---------------------------------------------------------------------------------------------
                                                       []                                    [10 , 20 , 15 , 18 , 5]
      
	  1                  5                           [5]                                   [10 , 20 , 15 , 18]

	  2                10                          [5 , 10]                             [20 , 15 , 18]
	  
	  3                15                          [5 , 10 , 15]                       [20 , 18]
	  
	  4                18                          [5 , 10 , 15 , 18]                 [20]
	  
	  5               20                          [5 , 10 , 15 , 18 , 20]          []
	  
How  long  is  the  procedure  repeated ?  ---> Until  input  list  is  empty
'''
def sort(a):
    b = a.copy()

    for i in range(len(b)):
        for j in range(i + 1, len(b)):
            if b[i] > b[j]:
                b[i], b[j] = b[j], b[i]

    return b



a = list(map(int,input().split()))
c = sort(a)
print('Sorted list:', c)
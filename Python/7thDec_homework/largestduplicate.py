'''
Write  a  function  for  duplicate  largest.

Function  should  return  a  list  containing  indexes  of  each  largest  element

Also  print  number  of  times  largest  element  is  repeated

Assume  that  largest  element  is  present  at  multiple  locations  of  list

Input  List :  [10 , 20 , 30 , 25 , 18 , 30 , 19 , 18 , 30 , 25]
			           0     1     2     3    4     5     6    7     8     9

What  is  the  output  list ?  --->  [2 , 5 , 8]
Number  of  times  largest  element  is  repeated : 3
'''
def duplar(a):
    b = []
    c = set(a)                   
    largest = max(c)             
    for i in range(len(a)):
        if a[i] == largest:
            b.append(i)           

    return b

a = eval(input('Enter list with duplicate largest elements: '))
b = duplar(a)                    
print('Output list:', b)
print('Number of times largest element is repeated:', len(b))
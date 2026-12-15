'''
Write  a  function  to  return  transpose  a  matrix
  
1) Let  input  be  [[10 , 20 ,  30] , [40 , 50 , 60]]
	What  is  the  output  ?  --->  [[10 , 40] , [20 , 50] , [30 , 60]]	
'''

def transpose(a):
    b = []
    for i in range(len(a[0])):
        c = []
        for j in range(len(a)):
            c.append(a[j][i])
        b.append(c)
    print(b)

a = eval(input("Enter a matrix: "))
transpose(a)

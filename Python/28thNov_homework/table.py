'''
Write  a  function  to  print  mathematical  table  of  a  number

Let  input  be  7,
What  is  the  output ?  --->  7 * 1 = 7
                       						 7 * 2 = 14
			  								 7 * 3 = 21
												 .....
											 7 * 10 = 70
'''
def  tables(a):
    for i in range(1,11):
        print(a,'*',i,' ','=',a*i)
if __name__=="__main__":
	a=int(input())
	tables(a)
	
	 
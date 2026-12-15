'''
Write  a  function  to  delete  'all'  occurences  of  'x'  from  the  list

Let  1st  input  be   [10 , 20 , 15 , 18 , 19 , 15 , 17 , 20 , 15 , 14]  and
2nd  input  be  15
What  is  the  output ?  ---> [10 , 20 ,  18 , 19 , 17 , 20 , 14]
'''
def  del_element(l,x):
	b=[]
	for i in l:
		if i!=x:
			b.append(i)
		else:
			continue
	print(b)
			
			
	
while  True:
	l=list(map(int,input().split()))
	x=int(input())
	del_element(l,x)
	ch = input('Would  you  like  to  delete  another  element  (y / n) ?  :  ')
	if  ch  in  'Nn':
		break
# End  of  while  loop
print('Good  Bye')
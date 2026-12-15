'''
Write  a  function  to  return  a  list  of  +ve  values , -ve  values  and  0's  in  a  list

					     
Input  list --->  [-10 , 20 , 0 , -40 , 0 , 50 , -60]

Output  list : [2 , 3 , 2]
'''				        
def  count(a):
	p=n=z=0
	for i in a:
		if i<0:
			n+=1
		elif i>0:
			p+=1
		else:
			z+=1
	print(n,z,p)
# End  of  the  function	
a=list(map(int,input().split()))
count(a)
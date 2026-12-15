'''
Write  three  functions:
a) first_element() :  Return  first  element  of  the  list  and  None  if  list  is  empty

b) last_element() :  Return  last  element  of  the  list  and  None  if  list  is  empty

c) middle_list() :  Return  list  of  all  elements  except  first  and  last  elements,  
						    return  None  if  list  is  empty   and  
							return  empty  list  if  list  has  two  elements
'''
def  first_element(l):
	for i in range(len(l)):
		if len(l)>0:
			return l[0]
		else:
			return None
def  last_element(l):
	for i in range(len(l)+1):
            if len(l)>0:
                return l[-1]
            else:
                return None
def  middle_list(l):
	for i in range(1,len(l)):
		print(l[i],end=' ')
l=list(input('Enter a list'))
a=first_element(l)
print(a)
b=last_element(l)
print(b)
middle_list(l)
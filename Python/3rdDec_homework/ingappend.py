'''
Write  a  program  to  append  'ing'  to  input  string.
Append  'ly'  to  the  string  if  the  string  already  ends  with  'ing'.
Leave  the  string  unchanged  if  string  has  lessthan  three  characters

1) What  is  the  output  if  input  is  'interest' ?  ---> interesting

2) What  is  the  output  if  input  is  'interesting' ? ---> interestingly

3) What  is  the  output  if  input  is  Hi ?  ---> Hi  itself
'''
def  f1(a):
	if len(a)<3:
		return a
	elif a.endswith('ing',-3,len(a)+1):
		a+='ly'
	else:
		a+='ing'
	return a	

a=input("Enter a string:")
b=f1(a)
print(b)
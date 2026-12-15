'''
Let  input  be  ['Swathi' , 'King' , 'Anand' , 'Srinivas' , 'Zebra' , 'Amar' ]

Output : [['Swathi' , 'Srinivas'] , ['Anand' , 'Amar'] , ['Zebra'] , ['King']]

1) Do  not  sort  the  lists

2) What  is  list  b ?  --->   First  char  of  each  string  in  input  list  without  duplicates

3) What  does  list  'b'  finally  have ?  --->  ['S' , 'K' , 'A' , 'Z']
    
4) c = []

5) Iteartion  1 :  d  = ['Swathi' , 'Srinivas']
                           c =  [['Swathi' , 'Srinivas']]

6) Iteartion  2 :  d  =  ['King']
                           c =  [['Swathi' , 'Srinivas'] , ['King']]

7) Iteartion  3 :  d  =  ['Anand' , 'Amar']
                           c =   [['Swathi' , 'Srinivas'] , ['King'] , ['Anand' , 'Amar']]

8) Iteartion  4 :  d  =  ['Zebra']
                           c =   [['Swathi' , 'Srinivas'] , ['King'] , ['Anand' , 'Amar'] , ['Zebra']]
'''
def   nested_list(a):
	c=[]
	for i in a:
		c.append(i[0])
	
	e=[]
	for i in c:
		d=[]
		for j in a:
			
			if j[0]==i:
				d.append(j)
		e.append(d)
	print(e)
# End  of  the  function	
a = eval(input('Enter  list  of  strings :  '))	
nested_list(a)
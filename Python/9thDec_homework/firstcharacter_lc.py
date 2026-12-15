'''
(Home  work)
Repeat   previous  program  with  comprehension

Input :  ['hyd' , 'pune' , 'chennai' , 'vijayawada']

Output :  ['H' , 'P' , 'C' , 'V']
'''
def capital(l):
    a=[l[i][0].upper() for i in range(len(l)) ]
    print(a)
l=eval(input("Enter a string: "))
capital(l)
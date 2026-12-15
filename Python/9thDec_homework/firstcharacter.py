'''
(Home  work)
Write  a  program  to  extract  1st  character  of  each  string  in  capital  letters  in  a  list  of  srings  without  comprehension

Let  input  be   ['hyd' , 'pune' , 'chennai' , 'vijayawada']
What  is  the  output ?  ---> ['H' , 'P' , 'C' , 'V']
'''
def capital(l):
    a=[]
    for i in range(len(l)):
        a.append(l[i][0].upper())
    print(a)
l=eval(input("Enter a string: "))
capital(l)
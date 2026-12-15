'''
Write  a  program  to  sort  string  in  alphabetical  order

Let  input  be  RAJESH
What  is  the  output ?  ---> AEHJRS
'''
def  sort(a):
    a=sorted(a)
    b=''.join(a)
    print(b)
a=input("Enter a string: ")
sort(a)
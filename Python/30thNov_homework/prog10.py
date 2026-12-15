'''
Write  a  function  to  return  first  two  and  the  last  two  characters  of  the  string
Return  an  empty  string  if  string  has  less  than  four  characters

1) Let  input  be  PYTHON
    What  is  the  output ?  ---> PYON

2) Let  input  be  Hyd
    What  is  the  output ?  --->  Nothing
'''
def  first_last(l):
    if len(l)>=4:
        l=l[0:2]+l[-2:]
        print(l)
    else:
        print(' ')
l=input("Enter elements:")
first_last(l)
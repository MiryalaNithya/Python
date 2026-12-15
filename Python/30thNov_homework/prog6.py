'''
# Write  a  function  which  returns  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
def  has_duplicates(??):
    return  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
# End  of  the  function
How  to  read  list
How  to  call  has_duplicates()  function
How  to  print  the  result  i.e. True / False
'''

def has_duplicates(l):
    s=[]
    c=0
    for i in l:
        if i not in s:
           s.append(i)
        else:
            c+=1
    if c>0:
        return True
    else:
        return False
l=list(input("Enter the elements: "))
b=has_duplicates(l)
print(b)
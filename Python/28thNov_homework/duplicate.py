# Write  a  function  which  returns  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
def  has_duplicates(l):
    c=0
    l1=[]
    for i in l:
        if i not in l1:
            l1.append(i)
        else:
            c+=1
    if c>0:
        return True
    else:
        return False
l=list(input("Enter a list of elements separated by space: ").split())
a=has_duplicates(l)
print(a)
        


# # End  of  the  function
# How  to  read  list
# How  to  call  has_duplicates()  function
# How  to  print  the  result  i.e. True / False
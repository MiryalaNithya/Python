# Write  a  function  for  string  length  without  using  len()  function
def  length(s):
    c=0
    for i in s:
        c+=1
    return c
s=input("Enter a string")
b=length(s)
print(b)
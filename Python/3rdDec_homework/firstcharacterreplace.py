'''
Write  a  program  to  replace  every  occurance  of  first  character  in  the  string  with  '*'  except  first  character

Let  input  be  'babble'
What  is  the  output ?  ---> ba**le
'''
def  replace(a):
    
    s=a[0]+a[1:].replace('b','*')
    return 	s

a=input("Enter a string: ")
b=replace(a)
print(b)
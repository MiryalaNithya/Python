# startswith()  method  demo  program  (Home  work)
a = 'Hyderabad is green city'
print(a . startswith('Hyd'))  #True
print(a . startswith('Sec'))  #False
print(a . startswith('hyd')) #False
print(a . startswith('green' , 13))  #True
print(a . startswith('is' , 10 , 20)) #True


'''
startswith()  method
-------------------------
1) str1 . startswith(str2) 
   What  does  it  do ?  --->  Returns  True  when  str1  starts  with  str2  and  False  otherwise

2) str1 . startswith(str2 , x) 
    What  does  it  do ?  ---> Returns  True  when  str1  starts  with  str2  from  index  'x'  and  False  otherwise

3) str1 . startswith(str2 ,  x , y) 
    What  does  it  do ?  --->  Returns  True  when  str1  starts  with  str2  between  indexes  x  and  y - 1  and  False  otherwise
'''
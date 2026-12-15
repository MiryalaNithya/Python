# endswith()  method  demo  progrram (Home  work)
a = 'Hyd is green city'
print(a . endswith('city'))  #True
print(a . endswith('town'))# False
print(a . endswith('green' , 3 , 12)) #True
print(a . endswith('green' , 3 , 13))  #False
print(a . endswith(' ' , 3 , 13))  #True
print(a . endswith('city' , 13)) #True


'''
endswith()  method
-------------------------
1) str1 . endswith(str2) 
   What  does  it  do ?  --->  Returns  True  when  str1  ends  with  str2  and  False  otherwise

2) str1 . endtswith(str2 , x , y) 
    What  does  it  do ?  ---> Returns  True  when  str1  ends  with  str2  between  indexes  x  and  y - 1  and  False  otherwise
	
3) str1 . endtswith(str2 , x) 
    What  does  it  do ?  --->  Returns  True  when  str1  ends  with  str2  between  indexes  x  and  len(str1) - 1  and  False  otherwise	
'''
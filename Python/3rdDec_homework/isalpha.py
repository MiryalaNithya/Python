#  isalpha()  method  demo  program (Home  work)
print('Hyd'  . isalpha())  #   True
print('Rama  Rao'  . isalpha())  #  False 
print('Hyd4'  . isalpha())  #   False
print('Hyd$'  . isalpha())  #  False 
print('9247'  .  isalpha()) #  False  
print('+-$'    .  isalpha())   #  False 
print('A2#'  .   isalpha())  #  False 
print(''  .  isalpha())   #   False
print(' '  .  isalpha())  #  False 


'''
isalpha()  method
---------------------
1) When  does  the  method  return  True ? ---> When  every  character  of  the  string  is  an  alphabet

2) When  does  it  return  False  ?  --->  When  string  has  at  least  one  digit (or) special  character
																			    (or)
															   when  string  does  not  have  alphabets 
'''
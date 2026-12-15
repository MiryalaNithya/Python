# isdigit()  method  demo  program  (Home  work)
print('9247' . isdigit())  #   True
print('92a47' . isdigit()) # False
print('92$47' . isdigit())  #  False
print('Hyd' . isdigit()) #  False
print('+-$' . isdigit())  #  False
print('A2#' . isdigit()) #  False
print('' . isdigit())    #  False
print(' ' . isdigit()) #  False
print(9247 . isdigit()) #Error


'''
isdigit()  method
--------------------
1) When  does  the  method  return  True  ?  --->  When  every  character  of  the  string  is  a  digit

2) When  does  it  return  False ?  --->  When  string   has  at  least  one  alphabet  (or) special  character
																		   (or)
															  when  string  does  not  have  digits 
'''
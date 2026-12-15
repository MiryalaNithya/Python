# isspace()  method  demo  program  (Home  work)
print('\n  A\t' . isspace()) #   False
print('\n  \t' . isspace())  #  True
print('\n  7\t' . isspace())  #  False
print('\n' . isspace())   #True
print('\n  $\t' . isspace())#False
print('\t' . isspace())   #True
print('' . isspace())  #   False
print(' ' . isspace())  #True



'''
isspace()  method
---------------------
1) When  does  it  return  True ?  ---> When  every  character  of  the  string  is  white  space  character

2) When  does  it  return  False ?  --->  When  string  has  at  least  one  alphabet, digit (or)  special  character
																		(or)
															  when  string  does  not  have  white  spaces
'''
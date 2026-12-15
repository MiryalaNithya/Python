# isupper()  method  demo  program  (Home  work)
print('HYd' . isupper())  #   False
print('HYD' . isupper())  #  True
print('9247' . isupper())  #  False
print('RAMA  RAO' . isupper())  #True
print('+-$' . isupper())  #  False
print('HYD123' . isupper())  #True
print('HYD+-$' . isupper()) #True
print('' . isupper())    #  False
print('A2#' . isupper()) #True



'''
isupper()  method
----------------------
1) When  does  the  method  return  False ?  ---> When  string  has  at  least  one  lowercase  alphabet
																								(or)
															                 When  string  does  not  have  uppercase  alphabets 

2) When  does  it  return  True ?  ---> When  string  does  not  have  lowercase  alphabets 
																						and
															string  should  have  at  least  one  uppercase  alphabet
'''
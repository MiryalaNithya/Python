# islower()  method  demo  program  (Home  work)
print('hyD' . islower()) #  False
print('hyd' . islower())  #  True
print('9247' . islower())   #   False
print('rama  rao' . islower()) #True
print('+-$' . islower())  #False
print('hyd+-$' . islower()) #True
print('abc123' . islower()) #True
print('' . islower())   #False
print('a2#' . islower()) #True


'''
islower()  method
---------------------
1) When  does  the  method  return  False ?  --->  When  string  has  at  least  one  uppercase  alphabet
																								(or)
																			  When  string  does  not  have  lowercase  alphabets  

2) When  does  it  return  True ?  --->  When  string  does  not  have  uppercase  alphabets
																						and
															 string  should  have  at  least  one  lowercase  alphabet

3) What  is  the  difference  between  upper() , lower()  and  isupper() , islower() ?  --->											
												upper() , lower()  are  conversion  methods  but  isupper() , islower()  are  conditional  
												methods  becoz  they  return  True  (or)  False
'''
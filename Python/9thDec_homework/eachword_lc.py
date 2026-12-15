'''
(Home  work)
Repeat   previous  program  with  comprehension

Input :  hyd  is  green  city

Output :  [['HYD' , 3] , ['IS' , 2] , ['GREEN' , 5] , ['CITY' , 4]]
'''
def word_length(a):
    b = [[i.upper(), len(i)] for i in a.split()]
    return b
# End of the function

a = input("Enter a sentence: ")
res = word_length(a)
print(res)
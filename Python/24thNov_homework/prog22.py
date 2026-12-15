# Find  outputs(Home  work)
'''def  add(a = 10 , b , c):
        pass'''
def  add( * , a = 10 , b , c ):
        return  a + b + c
# End  of  the  function
print(add(a = 30 , b = 40 , c = 50))
print(add(b = 60 , c = 70))
print(add(c = 80 , b = 90 , a = 100))
#print(add(c = 25 , a = 43))
print(add(1 , 2 , 3))
'''def  add(a , b = 10 ,  c ,  * , d  , e = 20 , f):
		pass'''
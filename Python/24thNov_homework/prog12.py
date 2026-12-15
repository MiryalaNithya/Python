# Default  arguments  demo  program
def   add(a  , b = 20 , c = 30):
        return   a + b + c
#end  of  the  functiom
print(add(100))
print(add(100 , 200))
print(add(100 , 200 , 300))
print(add(100 , c = 200))
print(add(c = 100 , b = 200 , a = 300))
print(add(c = 100 , a = 200))
#print(add())
#print(add(a = 100 , 200))
#print(add(100 ,  , 300))
#print(add(100 ,  b , 300))
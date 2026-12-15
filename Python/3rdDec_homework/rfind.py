a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'

index = a.rfind('is')

while index != -1:
    print(index)
    index = a.rfind('is', 0, index)

print('End')

'''
rfind()  method
-------------------
1) What  does  str1 . rfind(str2 , x , y)  do ?  --->  Returns  index  of  str2  in  str1   between  indexes  y - 1  downto  x
																			  i.e. right  to  left

2) What  does  str1 . rfind(str2)  do ?  --->  Returns  index  of  str2  in  str1   between  indexes  len(str1) - 1  downto  0
																     i.e. right  to  left

3) What  does  str1 . rfind(str2 , x)  do ?  --->  Returns  last  occurance  of  str2  in  str1  irrespective  of  index  'x'

4) How  many  arguments  can  rfind()  method  have ?  --->  1  , 2  (or)  3

5) What  does  rfind()  method  return  (+ve  (or)  -ve  index) ?  --->  +ve  index  even  though  search  is  from  right  to  left

7) What  does  rfind()  method  do  if  str2  is  not  in  str1 ?  ---> Returns  -1
'''
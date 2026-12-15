'''
Write  a   function  to  return  the  char  which  is  repeated  max  number  of   times

Input  :  RAMA RAO
Convert  input  to  set :   {'R' , 'A' , 'M' , ' ' , 'O'}

How  many  R's  are  in  the  string ?  --->  2

How  many  A's  are  in  the  string ?  ---> 3

How  many  M's  are  in  the  string ?  ---> 1

How  many  spaces  are  in  the  string ?  --->  1

How  many  O's  are  in  the  string ?  --->  1

ctr = 3

mode =  'A'

What  is  the   result ?  ---> 'A'
'''
def mode(a):
    c = 0
    m = ''

    for i in range(len(a)):
        ctr = a.count(a[i])

        if ctr > c:
            c = ctr
            m = a[i]

    return m


a = input("Enter a string: ")
print("Most repeated character:", mode(a))
'''
Write  a  program  to  print  number  in  words
 
Let  input  be  123456789
What  is  the  output ?  --->  Tweleve  crores  thirty  four  lakhs  fifty  six  thousand  seven  hundred  eighty  nine
 
1) a = ['' , 'One' , 'Two' , 'Three' , 'Four' , 'Five' , 'Six' , 'Seven' , 'Eight' , 'Nine' , 'Ten' ,   'Eleven' , 'Twelve' ,
           'Thirteen' , 'Fourteen' , 'Fifteen' , 'Sixteen' , 'Seventeen' ,  'Eightteen' , 'Nineteen']
 
2) b = [''  , '' , 'Twenty' , 'Thirty' , 'Forty' , 'Fifty' , 'Sixty' , 'Seventy' , 'Eighty' , 'Ninety']
            0     1          2              3            4             5           6              7               8               9

3) s = ''
 
4) How  to  concatenate  92  in  words  to  global  variabe  's' ?  ---> b[92 // 10]  and  a[92 % 10]  = b[9]  and  a[2]
    How  to  concatenate  50  in  words  to  global  variabe  's' ?  --->  b[50 // 10]  and  a[50 % 10]  = b[5]  and  a[0]
 
5) How  to  concatenate  14  in  words  to  global  variabe  's' ?  --->  a[14]
    How  to  concatenate  4  in  words  to  global  variabe  's' ?  ---> a[4]
 
6) How  to  obtain  crores  part  of  123456789 ?  --->  123456789 // 10000000 = 12
    How  to  obtain  lakhs  part  of  123456789 ?  --->  123456789 // 100000 % 100 = 1234 % 100 = 34
    How  to  obtain  thousands  part  of  123456789 ?  --->  123456789 // 1000 % 100 = 123456 % 100 = 56
    How  to  obtain  hundreds  part  of  123456789 ?  --->  123456789 // 100 % 10  = 1234567 % 10 = 7
    How  to  obtain  last  two  digits  of  the  number ?  ---> 123456789 % 100 = 89
'''

'''
1) words(92 , 'Crores')  
    What  is  concatenated  to  global  variable  's' ? ---> 	 
 
2) words(50 ,  'Lakhs')  
    What  is  concatenated  to  global  variable  's' ? --->
 
3) words(14 , 'Thousand')
    What  is  concatenated  to  global  variable  's' ? --->  
 
4) words(7 , 'Hundred') 
    What  is  concatenated  to  global  variable  's' ? --->  

5) words(0 , 'Crores')   
    What  is  concatenated  to  global  variable  's' ? --->  
'''
a = ['' , 'One' , 'Two' , 'Three' , 'Four' , 'Five' , 'Six' , 'Seven' , 'Eight' , 'Nine' , 'Ten' , 'Eleven' , 'Twelve' , 
       'Thirteen' , 'Fourteen' , 'Fifteen' , 'Sixteen' , 'Seventeen' , 'Eightteen' , 'Nineteen']
b = ['' , '' , 'Twenty' , 'Thirty' , 'Forty' , 'Fifty' , 'Sixty' , 'Seventy' , 'Eighty' , 'Ninety']
n = int(input('Enter any number (max : 999999999)  : '))  
#    0    1         2              3            4             5            6                7            8               9
s = '' 
def  words(n , units):	 
    global s
    if n>=20:
        s+=b[n//10]+' '+a[n%10]+' '
    else:
        s+=a[n]
    if n>0:
        s += units + ' '
    return s
words(n//10000000,'crores')
words(n//100000%100,'lakhs')
words(n//1000%100,'thousand')
words(n//100%10,'hundred')
words(n%100,'')

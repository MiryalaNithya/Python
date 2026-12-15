'''
Write  a  program  to  reverse  each  word  of  the  sentence

1) Let  input  be  Hyd  is  green  city
    What  is  the  output ?  ---> dyH si neerg ytic

2) Hint: Use  for  each  loop  and  also  slice
'''
def  rev_each_word(a):
    a=a.split(' ')
    s=''
    for i in a:
        s+=i[::-1]+' '
    return s
a=input("Enter a string: ")
b=rev_each_word(a)
print(b)

  
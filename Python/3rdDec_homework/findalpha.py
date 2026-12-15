'''
Write  a  program  to  determine  user  input  is  alphabet , digit , white space  or  special  character

1) What  are  the  three  outputs  if  input  is  'A' ?  ---> Alphanumeric  character , Alphabet character , Upper case  alphabet

2) What  are  the  three  outputs  if  input  is  'a' ?  ---> Alphanumeric  character , Alphabet character , lower case  alphabet

3) What  are  the  two  outputs  if  input  is  '7' ?  ---> Alphanumeric  character , digit  character

4) What  is  the  output  if  input  is  '$' ?  ---> Special  character

5) What  is  the  output  if  input  is  <spacebar> ?  ---> White  space

6) What  is  the  output  if  input  is  <tab>  key ?  ---> White  space

7) What  is  the  output  if  input   is   <enter>   key ?  ---> White  space
'''

a = input('Enter a character: ')

if a.isalnum():
    print('Alphanumeric character')

if a.isalpha():
    print('Alphabet character')

    if a.isupper():
        print('Upper case alphabet')
    else:
        print('Lower case alphabet')

elif a.isdigit():
    print('Digit character')

elif a.isspace():
    print('White space')

else:
    print('Special character')
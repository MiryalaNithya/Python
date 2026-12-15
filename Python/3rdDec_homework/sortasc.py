'''
Write  a  program  to  sort  string  such  that  alphabets  in  alphabetical  order  and  digits  in  ascending  order

Let  input  be  Z9K3PA7D51
What  is  the  output ?  ---> ADKPZ13579

1)What  is  the  result  after  input  is  sorted ?  --->  '13579ADKPZ'

2) alpha = '' + 'A' + 'D' + 'K' + 'P' + 'Z'
    digit = '' + '1' + '3' + '5' + '7' + '9'

3) What  is  the  result  after  alpha  and  digit  are  concatenated ?  ---> 'ADKPZ13579'
'''
def alpha_digit(a):
    s = ''
    a = sorted(a)

    alpha = ''
    digit = ''

    for i in a:
        if i.isalpha():
            alpha += i
        elif i.isdigit():
            digit += i

    s = alpha + digit

    return s


a = input("Enter a string: ")
b = alpha_digit(a)
print(b)
'''
Write  a  function  to  test  a  string  is  palindrome  (or)  not

What  is  a  palindrome  string  ?  ---> Input  string  and  reverse  string  should  be  the  same
'''
def  palin(a):
    if a==a[::-1]:
        return True
    else:
        return False
a=input("Enter a string: ")
b=palin(a)
if b==True:
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")
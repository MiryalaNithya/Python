'''
2) Write  a  function  to  reverse  a  number  and  also  write  a  function  to  test  whether  it  is  palindrome  or  not
     (A  number  is  called  palindrome  when  input  number  and  reverse  number  are  same)
     Input : 678
     Reverse  number : 876
     Not  palindrome  becoz  678  and  876  

      Input : 121 
      Reverse  number : 121
      Palindrome
'''
def palindrome(n):
    temp = n
    rev = 0

    while n > 0:
        r = n % 10
        rev = rev * 10 + r
        n = n // 10

    if temp == rev:
        print("Palindrome")
    else:
        print("Not a palindrome")
n=int(input("Enter a number"))
palindrome(n)
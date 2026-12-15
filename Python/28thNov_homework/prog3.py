'''
3) Write  a  function  to  test  a  number  is  perfect  or  not
    (A  number  is  called  perfect  when  sum  of  divisors  is  same  as  input  number)
     Input : 6
    Output : Perfect  number  becoz  1 + 2 + 3 = 6
    
    Input : 14
    Output : Not  a  perfect  number  becoz  1 + 2 + 7 = 10  but  not  14
    
    Input : 28
    Output : Perfect  number  becoz   1 + 2 + 4 + 7 + 14 = 28
'''
def perfect(n):
    s = 0
    for i in range(1, (n//2)+1):
        if n % i == 0:
            s += i

    if s == n:
        return True
    else:
        return False

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    if perfect(n):
        print("A Perfect number")
    else:
        print("Not a Perfect number")
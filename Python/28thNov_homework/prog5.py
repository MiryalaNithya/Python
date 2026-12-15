'''
5) Write  a  function  to  test  a  number  is  armstrong  number  or  not
     Input : 153
     Output :  Armstring  becoz  1 ^ 3 + 5 ^ 3 + 3 ^ 3 = 153
     
     Input :  1234
     Output :  Not  armstring  becoz   1 ^ 4 + 2 ^ 4 +  3 ^ 4 + 4 ^ 4 = 1 + 16 + 81 + 256 = 354
'''
def armstrong(n):
    n=str(n)
    s=0
    for i in n:
        s+=int(i)**3
    if int(s)==int(n):
        return True
    else:
        return False
if __name__=="__main__":
    n=int(input("Enter a number: "))
    if armstrong(n):
        print("Armstrong Number")
    else:
        print("Not an Armstrong Number")



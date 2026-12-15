'''
9) Write  a  function  for  n!
     Formula  for  n!  :  1 * 2 * 3 *  ....  * n
     Input : 5
     Output : 120
'''
def factorial(n):
    s = 1
    for i in range(1,n+1):
            s *= i
    return s

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    b=factorial(n)
    print(b)
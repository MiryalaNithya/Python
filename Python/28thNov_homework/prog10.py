from prog9 import factorial
def allfactorial(n):
    for i in range(1,n+1):
        b=factorial(i)
        print(f'{i}!={b}')
n=int(input("Enter a number"))
allfactorial(n)
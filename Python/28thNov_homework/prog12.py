from prog11 import ncr
def pascal(n):
    for i in range(n):
        for j in range(i + 1):
            print(ncr(i, j), end=" ")
        print()

n = int(input("Enter number of rows: "))
pascal(n)
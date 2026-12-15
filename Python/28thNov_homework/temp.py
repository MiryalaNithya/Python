import prog7
n=int(input())
for i in range(1,n+1):
    if prog7.perfectsquare(i):
        print(i,end=' ')

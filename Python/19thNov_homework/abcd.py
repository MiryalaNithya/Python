n=int(input())
char=65
for i in range(1,n+1):
    print(" " * (n-i), end="")
    for j in range(i):
        print(chr(65+j), end=" ")
    print()
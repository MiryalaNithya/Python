n=int(input("How many lines? : "))
s=' '*(n-1)
for i in range(1,n+1):
    print(s,"*" *(2*i-1))
    s = (n-i-1) *' ' 
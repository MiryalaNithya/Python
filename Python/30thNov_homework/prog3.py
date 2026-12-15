'''
1.Count of odd numbers in list
'''
def odd(l):
    for i in l:
        if i%2!=0:
            print(i,end='')
l=list(map(int,input().split()))
odd(l)
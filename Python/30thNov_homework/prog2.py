'''
Finding common elements in two lists
'''

def common(a,b):
    for i in range(len(a)):
        for j in range(len(b)):
            if a[i]==b[j]:
                print(a[i],end='')
a=list(input("Enter the elements"))
b=list(input("Enter the elements"))
common(a,b)
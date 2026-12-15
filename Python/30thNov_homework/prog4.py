'''
2.given two lists and asked to return a list containing common elements in both lists in the order of list-1.Element should not be repeated in the result list
'''

def commonelements(a,b):
    l=[]
    for i in range(len(a)):
        for j in range(len(b)):
            if a[i]==b[j] and a[i] not in l:
                l.append(a[i])
    print(l)
a=list(input("Enter the elements"))
b=list(input("Enter the elements"))
commonelements(a,b)
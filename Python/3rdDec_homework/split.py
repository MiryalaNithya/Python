'''
Write  a  program  to  evaluate  an  expression  which  contains  only  +  symbols
Let  input  be  23 + 456 + 7 + 8912

Print  the  sum

Hint:  Use  split()  method
'''
def  evaluate(a):
    s=0
    a=a.split('+')
    for i in range(len(a)):
        s+=int(a[i])
    return s
a=input("Enter string: ")
b=evaluate(a)
print(b)
    
def even_odd(s):
    odd=''
    even=''
    for i in range(len(s)):
        if i%2==0:
            even+=s[i]
        else:
            odd+=s[i]
    print(even)
    print(odd)
s=input("Enter a string: ")
b=even_odd(s)

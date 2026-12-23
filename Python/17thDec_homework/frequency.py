'''
(Home  work)
Write  a  program  to  determine  frequency  of  each  alphabet  in  the  string   in  alphabetical  order
(ignoring  the  case)

Let  input  be   RamA raO
What  is  the  output ?  --->  {'A' : 3 , 'M' : 1 , 'O' : 1 , 'R' : 2}  in  alphabetical  order
'''

def frequency(str):
    a = {}

    for ch in str.upper():
        if ch.isalpha():
            if ch in a:
                a[ch] = a[ch] + 1
            else:
                a[ch] = 1

    return dict(sorted(a.items()))


s = input('Enter a string: ')
result = frequency(s)
print(result)

'''
Write  a  program  to  print  distinct  vowels  of  the  string  by  using  set

1) Let  input  be  RamA  Rao
    What  is  the  output  ?  --->  AO  (case  is  ignored)

2) Both  input  and  output  are  strings
'''
def vowels(str):
    a = set()

    for i in str.upper():
        if i in 'AEIOU':
            a.add(i)

    b = ''.join(sorted(a))
    return b

s = input('Enter a string: ')
result = vowels(s)
print(result)
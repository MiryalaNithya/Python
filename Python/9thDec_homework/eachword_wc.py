'''
Write  a  program  to  append  each  word  of  the  sentence  and  its  length  to  a  list
(word  should  be  in  capital  letters)  without  comprehension

Let  input  be   hyd  is  green  city
What  is  the  output ?  --->  [['HYD' , 3] , ['IS' , 2] , ['GREEN' , 5] , ['CITY', 4]]
'''

def word_length(a):
    b = []
    c = a.split()

    for i in c:
        d = []
        d.append(i.upper())
        d.append(len(i))
        b.append(d)

    return b

a = input("Enter a sentence: ")
res = word_length(a)
print(res)
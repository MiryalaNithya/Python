'''
Write   a  program  to  count  number  of   characters , words ,  spaces , tabs , sentences , vowels  and  consonants  in  a   string

Input :  Rama Rao

List  'a'  --->   [8               2             1            0             0                4                 3]
                       Chars     Words   Spaces     Tabs     sentences    Vowels     Consonants
'''
def  count_all(string):	
    a=string.split()
    b=[]
    vc=0
    c=0
    b.append(len(string))
    b.append(len(a))
    b.append(string.count(' '))
    b.append(string.count('\t'))
    b.append(string.count('.'))
    for i in string.lower():
        if i in 'aeiou':
            vc += 1
        elif i.isalpha():
            c += 1

    b.append(vc)                    
    b.append(c)  
    print(b)
string=input("Enter a string: ")
count_all(string)
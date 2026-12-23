''' (Home  work)
Write  a  program  to  convert  a  string  to  dictionary

Input :  "Emp no = 25 , Emp name = Rama  Rao , sal = 10000.0 , gender = m"

What  is  the  output ?  --->  {Emp no : 25 , Emp name  :  Rama Rao , sal : 10000.0 , gender : m}

Hint :  Use  split()  method  twice
'''
def str_to_dict(a):
    b = {}

    for i in a.split(','):
        x = i.split('=')
        key = x[0].strip()
        value = x[1].strip()

        b[key] = value

    return b

s = input('Enter a string: ')
result = str_to_dict(s)
print(result)
'''
(Home  work)
Write  a  program  to  create  a  dictionary  with  emp  names  and  salaries

Hint:  Append  each  emp  name  and  salary  to  dictionary  'a'
'''

def create_dict(n):
    a = {}

    for i in range(n):
        name = input('Enter employee name: ')
        salary = float(input('Enter employee salary: '))

        a[name] = salary

    return a
n = int(input('Enter number of employees: '))

result = create_dict(n)

print(result)

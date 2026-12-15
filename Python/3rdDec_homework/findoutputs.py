# Find  outputs (Home  work)
a = '15:36:48'

print(a.split(':'))    # ['15', '36', '48']
print(a)               # 15:36:48


# Find  outputs  (Home  work)
a = 'Hyd\nis green\tcity'

print(a.split(' '))       # ['Hyd\nis', 'green\tcity']
print(a.split())          # ['Hyd', 'is', 'green', 'city']
print(a.split('green'))   # ['Hyd\nis ', '\tcity']
print(a.split(''))        # ValueError: empty separator


# Find  outputs  (Home  work)
a = 'Hyd\tis\tgreen\tcity'

print(a.split('\t'))   # ['Hyd', 'is', 'green', 'city']
print(a.split())       # ['Hyd', 'is', 'green', 'city']
print(a.split(' '))    # ['Hyd\tis\tgreen\tcity']


# Find  outputs (Home  work)
a = 'Hyd   is   green   city'

print(a.split())      # ['Hyd', 'is', 'green', 'city']
print(a.split(' '))   # ['Hyd', '', '', 'is', '', '', 'green', '', '', 'city']


# Find  outputs  (Home  work)
a = 'www.gmail.com'

print(a.split('.'))   # ['www', 'gmail', 'com']


#  Find  outputs  (Home  work)
a = ['15', '36', '48']
print(':'.join(a))   # 15:36:48

b = ('Hyd', 'is', 'green', 'city')
print(' '.join(b))  # Hyd is green city

c = {'10', '20', '15', '25', '52'}
print(','.join(c))  # Order may vary

d = ['www', 'gmail', 'com']
print('.'.join(d))  # www.gmail.com

e = [15, 36, 48]
print(':'.join(e))  # TypeError: integers are not allowed

f = ['Sankar', 'Dayal', 'Sarma']
print(''.join(f))   # SankarDayalSarma

g = range(5)
print('-'.join(g))  # TypeError: integers are not allowed


# Find  outputs  (Home  work)
a, b, c = 25, 10.8, 'Hyd'

print('a : {} \t b : {} \t c : {}'.format(a, b, c))
# a : 25    b : 10.8    c : Hyd

print('a : {0} \t b : {1} \t c : {2}'.format(a, b, c))
# a : 25    b : 10.8    c : Hyd

print('a : {2} \t b : {1} \t c : {0}'.format(a, b, c))
# a : Hyd    b : 10.8    c : 25

print('a : {2} \t b : {2} \t c : {2}'.format(a, b, c))
# a : Hyd    b : Hyd    c : Hyd

print('a : {x} \t b : {y} \t c : {z}'.format(x=a, y=b, z=c))
# a : 25    b : 10.8    c : Hyd

print('a : {x} \t b : {y} \t c : {z}'.format(z=a, y=b, x=c))
# a : Hyd    b : 10.8    c : 25

print('a : {z} \t b : {z} \t c : {z}'.format(z=a, y=b, x=c))
# a : 25    b : 25    c : 25


'''
What  are  0 , 1 , 2  called ?  --->  Indexes  of  arguments  in  format()  method
'''
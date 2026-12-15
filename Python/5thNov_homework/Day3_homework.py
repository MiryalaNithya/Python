
# Find outputs (Home Work)

a = [25, 10.8, 'Hyd', True, 3 + 4j, None, 'Hyd', 25]
print(a)
print(*a)
print(type(a))
print(id(a))
print(len(a))
a[2] = 'Sec'
print(a)
print(a[2:5])


# append() and remove() methods (Home work)

a = []
print(a)
a.append(25)
a.append(10.8)
a.append('Hyd')
a.append(True)
print(a)
a.remove('Hyd')
print(a)
a.remove('25')  # ERROR: ValueError because '25' is a string, but the list contains integer 25


# Find outputs (Home work)

a = [25, 10.8, 'Hyd']
print(a)
print(id(a))
print(a * 3)
print(a * 2)
print(a * 1)
print(a * 0)
print(a * -1)
print(a * 4.0)  # ERROR: TypeError because list cannot be multiplied by a float
a = a * 3
print(a)
print(id(a))
a = [25]
print(a, id(a))
print(a * a)  # ERROR: TypeError because list cannot be multiplied by another list


# list() function demo program

a = list('Hyd')
print(a)
print(type(a))
print(len(a))
b = (10, 20, 15, 18)
print(list(b))
print(list(range(5)))
print(list(25))  # ERROR: TypeError because integer is not iterable


# list() function
# 1) What does list(sequence) do? ---> Converts sequence to list
# 2) Is list(non-sequence) valid? ---> No, because list() expects an iterable
# 3) What does list(No-args) do? ---> Returns an empty list i.e. []
# 4) Finally list() function does typecasting


# Find outputs

a = []
print(type(a))
print(a)
print(len(a))
b = list()
print(b)
print(len(b))


# Slice demo program (Home work)

#       0      1       2        3      4     5     6      7
a = [25, 10.8, 3 + 4j, 'Hyd', True, None, 10.8, 'Hyd']
#      -8    -7      -6      -5     -4    -3    -2    -1

print(a[2:7])
print(a[::])
print(a[:])
print(a[::-1])
print(a[::2])
print(a[1::2])
print(a[::-2])
print(a[-2::-2])
print(a[1:4])
print(a[-4:-1])
print(a[3:-3])
print(a[2:-5])
print(a[-1:-5])


# Find outputs (Home work)

a = [25]
print(a[1])   # ERROR: IndexError because index 1 does not exist
print(a[1:])  # Valid: Returns an empty list


# Tricky program (Home work)

#   0    1    2    3    4
a = [10, 20, 30, 40, 50]
print(a, id(a))
a[1:4] = [60, 70]
print(a, id(a))
a[2:4] = [100, 200, 300]
print(a, id(a))


# List packing

a = 25
b = 10.8
c = 'Hyd'
d = True
e = [a, b, c, d]
print(e)
print(type(e))


# List unpacking

a = [25, 10.8, 'Hyd', True]
x, y, z, w = a
print('x:', x)
print('y:', y)
print('z:', z)
print('w:', w)

# x, y, z = *a  # ERROR: SyntaxError because unpacking * cannot be used like this in assignment
# x, y, z = a   # ERROR: ValueError because there are 4 values but only 3 variables
# a, b, c, d, e = a  # ERROR: ValueError because there are 4 values but 5 variables


# Find outputs (Home work)

#       0      1       2       3      4     5     6      7
a = [25, 10.8, 3+4j, 'Hyd', True, None, 10.8, 'Hyd']
x, y = a[3:5]
print('x:', x)
print('y:', y)

for x in a[2:7]:
    print(x)


# Tuple programs (Home work)

a = (25, 10.8, 'Hyd', True, 3+4j, None, 'Hyd', 25)
print(a)
print(*a)
print(type(a))
print(len(a))
print(a[2:5])
print(*a[2:5])

# a[2] = 'Sec'  # ERROR: TypeError because tuples are immutable
# a.append('Sec')  # ERROR: AttributeError because tuple has no append() method
# a.remove('Hyd')  # ERROR: AttributeError because tuple has no remove() method

a = 10, 20, 30
print(a)
print(a * 2)
a = 40, 50, 60,
print(a)
print(type(a))


# Find outputs (Home work)

a = (25)
b = 25,
c = 25
d = (25,)

print(type(a))
print(type(b))
print(type(c))
print(type(d))

print(a * 4)
print(b * 4)
print(c * 4)
print(d * 4)


# tuple() function demo program (Home work)

a = tuple('Hyd')
print(a)
print(type(a))
print(len(a))
b = [10, 20, 15, 18]
print(tuple(b))
print(tuple(range(5)))
print(tuple(25))  # ERROR: TypeError because integer is not iterable


# tuple() function
# 1) What does tuple(sequence) do? ---> Converts sequence to tuple
# 2) Is tuple(non-sequence) valid? ---> No, tuple() expects an iterable
# 3) What does tuple(No-args) do? ---> Returns an empty tuple


# Find outputs (Home work)

a = ()
print(type(a))
print(a)
print(len(a))
b = tuple()
print(b)
print(len(b))


# Tricky program (Home work)

a = (10, 20, 30)
print(a)
print(id(a))
a = a * 2  # Valid: Creates a new tuple
print(a)
print(id(a))


# Find outputs (Home work)

a = 25
b = 10.8
c = 'Hyd'
d = True
x = a, b, c, d
print(x)
print(type(x))


# Find outputs (Home work)

tpl = 25, 10.8, 'Hyd', True
a, b, c, d = tpl
print(a)
print(b)
print(c)
print(d)

# p, q, r, s = *tpl  # ERROR: SyntaxError because * cannot be used like this in assignment
# x, y, z = tpl  # ERROR: ValueError because there are 4 values but only 3 variables
# m, n, o, p, r = tpl  # ERROR: ValueError because there are 4 values but 5 variables


# Set object demo program (Home work)

a = {25, 10.8, 'Hyd', True, 3+4j, None, 25, 'Hyd'}
print(a)
print(type(a))
print(len(a))

# print(a[2])  # ERROR: TypeError because sets do not support indexing
# print(a[1:4])  # ERROR: TypeError because sets do not support slicing
# a[2] = 'Sec'  # ERROR: TypeError because sets do not support item assignment
# print(a * 2)  # ERROR: TypeError because sets do not support multiplication
# print(a * a)  # ERROR: TypeError because sets do not support multiplication


# Tricky program (Home work)

a = {1, 'Hyd', False, True, 0.0, '', 1.0, 0}
print(a)
print(len(a))
print(type(a))


# set() function demo program

a = set('Rama rAo')
print(a)
print(len(a))
print(set([10, 20, 15, 20]))
print(set((25, 10.8, 'Hyd', 10.8)))
print(set(range(10, 20, 3)))
print(set(25))  # ERROR: TypeError because integer is not iterable
print(set([25, 10.8, [], 'Hyd']))  # ERROR: TypeError because list is unhashable


# set() function
# 1) What does set(sequence) do? ---> Converts iterable to set
# 2) Is set(non-sequence) valid? ---> Depends on whether the object is iterable
# 3) What does set(No-args) do? ---> Returns an empty set


# Find outputs (Home work)

a = []
b = ()
c = {}
d = set()

print(type(a))
print(type(b))
print(type(c))
print(type(d))

print(a)
print(b)
print(c)
print(d)


# Tricky program: add() and remove() methods (Home work)

a = set()
a.add(25)
a.add(10.8)
a.add('Hyd')
a.add(True)
a.add(None)
a.add('Hyd')
a.add(1)
print(a)
print(len(a))

a.remove(25)
print(a)

# a.append(100)  # ERROR: AttributeError because set has no append() method
a.add(100)
# a.add(set())  # ERROR: TypeError because set is unhashable
a.add(())
# a.add([])  # ERROR: TypeError because list is unhashable
# a.add({})  # ERROR: TypeError because dictionary is unhashable


# How to print set in two different ways

a = {25, True, 'Hyd', 10.8}

print('Set with print function')
print(a)

print('Iterate thru set with for loop')
for x in a:
    print(x)


# Find outputs

print((32, 40.6, [39, 54.8], 'Hyd'))
# print({(32, 40.6, [39, 54.8], 'Hyd')})  # ERROR: TypeError because tuple contains an unhashable list


# Find outputs (Home work)

a = 'Hyd'
b = True
c = 25
d = 1
e = 'Hyd'

s = {a, b, c, d, e}
print(s)
print(len(s))
print(type(s))


# Find outputs (Home work)

s = {'Hyd', 25, True, 10.8}
print(s)

a, b, c, d = s
print(a)
print(b)
print(c)
print(d)


# Dictionary program (Home work)

a = {10: 'Ramesh', 20: 'Kiran', 15: 'Amar', 18: 'Sita'}
print(a)
print(type(a))

print(a[10])
print(a[20])
print(a[15])
print(a[18])

# print(a[19])  # ERROR: KeyError because key 19 does not exist
# print(a[0])  # ERROR: KeyError because key 0 does not exist
# print(a['Amar'])  # ERROR: KeyError because Amar is a value, not a key

a[15] = 'Krishna'
del a[20]
a[25] = 'Vamsi'

print(a)
print(len(a))

# print(a * 2)  # ERROR: TypeError because dictionaries do not support multiplication


# Find outputs (Home work)

a = {10: 'Hyd', 10: 'Sec'}
print(a)
print(len(a))

b = {'R': 'Red', 'G': 'Green', 'B': 'Blue', 'Y': 'Yellow', 'G': 'Gray', 'B': 'Black'}
print(b)
print(len(b))


# Tricky program (Home work)

a = {True: 'Yes', 1: 'No', 1.0: 'May be'}
print(a)
print(len(a))


# Find outputs (Home work)

# a = {[]: 25}  # ERROR: TypeError because list is unhashable

b = {(): 25}
print(b)

# c = {{ }: 25}  # ERROR: TypeError because dictionary is unhashable

d = {'Ramesh': [9948250500, 9848565090, 9440250404]}
print(d)
print(len(d))

# e = {set(): 10.8}  # ERROR: TypeError because set is unhashable


# Find outputs

a = {}
print(type(a))
print(len(a))
print(a)

b = dict()
print(type(b))
print(len(b))
print(b)


# How to print dictionary in different ways

a = {10: 'Ramesh', 20: 'Kiran', 15: 'Amar', 18: 'Sita'}

print('Dictionary with print function')
print(a)

print('Keys of dictionary')
for x in a:
    print(x)

print('Values of dictionary')
for x in a.values():
    print(x)

print('Tuples of dict_items object')
for x in a.items():
    print(x)

print('Elements of each tuple')
for x in a.items():
    print(x[0], x[1])

print('Keys and values of dictionary')
for key, value in a.items():
    print(key, value)

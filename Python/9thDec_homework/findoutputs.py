# 1 Find outputs (Home work)
a = [[10, 20], [30, 40, 50], [60, 70, 80, 90]]

print(a[0])       # [10, 20]
print(a[1])       # [30, 40, 50]
print(a[2])       # [60, 70, 80, 90]
print(len(a[0]))  # 2
print(len(a[1]))  # 3
print(len(a[2]))  # 4


# 2 Find outputs (Home work)
a = [[10, 20], [30, 40], [50, 60], [70, 80]]

for x in a:
    print(x)
# [10, 20]
# [30, 40]
# [50, 60]
# [70, 80]

print()
for x, y in a:
    print(x, y, sep='...')
# 10...20
# 30...40
# 50...60
# 70...80


# 3 Find outputs (Home work)
a = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]

for x in a:
    print(x)
# [10, 20, 30]
# [40, 50, 60]
# [70, 80, 90]

print()
for x, y, z in a:
    print(x, y, z, sep='...')
# 10...20...30
# 40...50...60
# 70...80...90


# 4 Find outputs (Home work)
a = [[10, 20], [30, 40, 50], [60, 70, 80, 90]]

for x in a:
    print(x)
# [10, 20]
# [30, 40, 50]
# [60, 70, 80, 90]

for x, y in a:
    print(x, y, sep='...')
# 10...20
# ValueError: too many values to unpack (expected 2)


# 5 Find outputs (Home work)
a = [[]]

print(a[0])   # []
print(a[0:])  # [[]]


# 6 Find outputs (Home work)
a = [[10, 20], [30, 40, 50], [60, 70, 80, 90]]

for x, y, *z in a:
    print(x, y, z, sep='...')
# 10...20...[]
# 30...40...[50]
# 60...70...[80, 90]

print()
for x, *y, z in a:
    print(x, y, z, sep='...')
# 10...[]...20
# 30...[40]...50
# 60...[70, 80]...90

print()
for *x, y, z in a:
    print(x, y, z, sep='...')
# 10...[]...20
# 30...[40]...50
# 60...[70, 80]...90

print()
for *x, y, *z in a:
    print(x, y, z, sep='...')
# SyntaxError: multiple starred expressions in assignment


# 7 Tricky program
a = [[10, 20], [30, 40, 50], [60, 70, 80, 90]]
print(a)
# [[10, 20], [30, 40, 50], [60, 70, 80, 90]]

b = a.copy()
a[0][1] = 25
a[1][2] = 55
a[2][3] = 95

print(b)
# [[10, 25], [30, 40, 55], [60, 70, 80, 95]]


# 8 Find outputs (Home work)
a = [[10, 'Rama', 1000.0], [20, 'Sita', 2000.0],
     [15, 'Rajesh', 3500.0], [18, 'Kiran', 2800.0],
     [5, 'Amar', 5000.0]]

print(sorted(a))
# [[5, 'Amar', 5000.0], [10, 'Rama', 1000.0],
#  [15, 'Rajesh', 3500.0], [18, 'Kiran', 2800.0],
#  [20, 'Sita', 2000.0]]

print(sorted(a, reverse=True))
# [[20, 'Sita', 2000.0], [18, 'Kiran', 2800.0],
#  [15, 'Rajesh', 3500.0], [10, 'Rama', 1000.0],
#  [5, 'Amar', 5000.0]]

print(a)
# [[10, 'Rama', 1000.0], [20, 'Sita', 2000.0],
#  [15, 'Rajesh', 3500.0], [18, 'Kiran', 2800.0],
#  [5, 'Amar', 5000.0]]


# 9 Find outputs (Home work)
a = [[10, 20], [30, 40, 50], [60, 70, 80, 90]]
b = [x for x in a for y in x]

print(b)
# [10, 10, 30, 30, 30, 60, 60, 60, 60]


# 10 Nested comprehension demo program (Home work)
a = [[j for j in range(i)] for i in range(5)]

print(a)
# [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3]]
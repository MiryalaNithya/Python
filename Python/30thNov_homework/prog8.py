'''  (Home  work)
Slice  demo  program
0      1       2        3      4       5       6       7
R      a      m        a               R       a       o
-8    -7     -6      -5     -4      -3     -2      -1
'''
a = 'Rama Rao'
print(a [ : 7 : 2])  #  a[0 : 7 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [ : 7])   #  a[0 : 7 : 1]  --->  string  from  indexes  0  to  6  in  steps  of  1  i.e.  Rama<space>Ra
print(a [2 : 4])   #  a[2 : 4 : 1]  --->  string  from  indexes  2  to  3  in  steps  of  1  i.e.  ma
print(a [2 : ])   #  a[2 : 8 : 1]  --->  string  from  indexes  2  to  7  in  steps  of  1  i.e.  ma<space>Rao
print(a [ : 4 ])   #  a[0 : 4 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [ : : 2])  #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [-6 : -1])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [-6 : ])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [: -4 : -1])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [-3 : -1])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [-3 : ])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [ : : ])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [ : ])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [ : : -1])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [ : : -2])  #  a[-1 : -9 : -2]  --->  string  from  indexes  -1   to  -8  in  steps  of   -2  i.e. oRaa
print(a [ -2 : : -2])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [2 : 8])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [2 : 8 : -1])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [ : -6 : -1])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [2 : -3])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [1 : 6 : 2])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [ : -5 : -5])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [2 : -5])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [2 : -5 : 2])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [ : 0 : -1])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [-5 : 0 : -2])   #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
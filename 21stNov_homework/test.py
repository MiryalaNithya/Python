a='ABC'
b='123'
c=''
for i in range(len(a)):
    c+=a[i]+b[i]
print(c)



a = "aaabbccccdd"
c = ''

for i in range(len(a)):
    if i == len(a)-1 or a[i] != a[i+1]:
        c += a[i]

print(c)

max_c=len(a)
a ="programming"
char=''
for i in a:
    c= a.count(i)
    if c<max_c:
        max_c=c
        char=i
print(max_c)
print(char)

a ="programming"
char='r'
s=''
for i in a:
    if i!=char:
        s+=i
print(s)

a ="programming"
r=a.split()


a ="Python programming is very interesting"
b=a.split()
max=''
for i in range(len(b)):
    if len(b[i])>len(max):
        max=b[i]
print(max)

a = "Python programming is very interesting"
b = a.split()

max = ''

for i in range(len(b)):
    if len(b[i]) > len(max):
        max = b[i]

print(max)


a = "Python programming is very interesting"
b = a.split()

min = b[0]

for i in range(len(b)):
    if len(b[i]) < len(min):
        min = b[i]

print(min)

b= a.split()
for i in range(len(b)-1,-1,-1):
    print(a[i],end=' ')
a = eval(input('Enter  1st  list  :  '))
b = eval(input('Enter  2nd  list  :  '))
c = []
for i in range(min(len(a),len(b))):
    c.append(a[i]+b[i])
print(c)
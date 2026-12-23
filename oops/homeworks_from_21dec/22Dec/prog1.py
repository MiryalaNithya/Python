'''  (Home  work)
Write  a  program  to  add  two  objects  where  each  object  has  three  values  and
store  results  in  third  object

1st  object   --->  x = 10 , y = 20 , z = 30

2nd  object --->  x = 40 , y = 50 , z = 60

3rd  object  --->  x = 10 + 40 = 50 , y = 20 + 50 = 70 , z = 30 + 60 = 90
'''
class Test:
    def get(self):
        self.a = int(input())
        self.b = int(input())
        self.c = int(input())

    def add(self, m, n):
        self.a = m.a + n.a
        self.b = m.b + n.b
        self.c = m.c + n.c

    def disp(self):
        print('x =', self.a)
        print('y =', self.b)
        print('z =', self.c)


a = Test()
b = Test()
c = Test()

print('First Object')
a.get()

print('Second Object')
b.get()

c.add(a, b)

print('Addition results')
c.disp()
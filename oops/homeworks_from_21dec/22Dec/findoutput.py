class c1:
    def m1(self):
        x = 10
        self.x = 20
        print(x)       # 10
        print(self.x)  # 20
        x += 5         # x = 15
        self.x += 7    # self.x = 27

    def m2(self):
        print(x)       # NameError: x is not defined
        print(self.x)  # Not executed
        self.x += 6    # Not executed

a = c1()
# a.m1()                # Executes m1()
# a.m2()                # NameError: x is not defined
# print(a.x)            # Not executed
# print(self.x)         # Not executed
# print(x)              # Not executed


class c2:
    def m1(self):
        print(id(self))

a = c2()
print(id(a))       # Address of object a
a.m1()             # Same address as id(a)

b = c2()
print(id(b))       # Address of object b
b.m1()             # Same address as id(b)

c = c2()
print(id(c))       # Address of object c
c.m1()             # Same address as id(c)
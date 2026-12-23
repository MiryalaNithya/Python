'''  (Home  work)
Write  a  program  to  determine  area  and  perimeter  of  triangle  and  represent  triangle  by  an  object

1) What  is  the  area  of  triangle ?  ---> sqrt(s * (s - a) * (s - b) * (s - c))

2) What  is  the  formula  for  's' ?  ---> (a + b + c) / 2

3) What  is  the  perimeter  of  triangle ?  ---> a + b + c
'''
import math

class Triangle:

    def get(self):
        self.a =  float(input('Enter first side: '))
        self.b =  float(input('Enter second side: '))
        self.c =  float(input('Enter third side: '))


    def test(self):
        if (self.a + self.b > self.c and
            self.b + self.c > self.a and
            self.a + self.c > self.b):
            return True
        else:
            print('Not a triangle')
            return False

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def peri(self):
        return self.a + self.b + self.c


# Creating object
t = Triangle()


t.get()

# Testing validity
if t.test():
    print('Area:', t.area())
    print('Perimeter:', t.peri())
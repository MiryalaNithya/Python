# #  Write  a  program  to  print  tables  like  a  slide  show
# How  to  read  number  of  tables
# How  to  print  tables  1  to  'n'   with  a  time  gap  of  5  seconds
import time

def table(n):

    for i in range(1, n+1):
        for j in range(1, 11):
            print(i, ' ', "*", j, ' ', "=", j*i)

        time.sleep(5)

n = int(input("Enter a number: "))
table(n)
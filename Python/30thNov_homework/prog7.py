import sys
sys.path.append('../28thNov_homework')
from table import tables
n=int(input())
for i in range(1,n+1):
    tables(i)
    input("Press Enter ")
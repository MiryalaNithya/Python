# Modify  the  following  program  with  index()  method
a = 'Hyd is green city. Hyd is hitec city. Hyd is his cityi'
a = 'Hyd is green city. Hyd is hitec city. Hyd is his cityi'

index = a.index('is')

while True:
    print(index)
    try:
        index = a.index('is', index + 1)
    except ValueError:
        break

print('End')


'''
index()  method
-------------------
It  is  same  as  find()  method  except  that  it  raises   error (but  not  -1) when  string  is  not  found

Syntax :  Same  as   find()  method
'''
a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'

try:
    index = a.rindex('is')

    while True:
        print(index)
        index = a.rindex('is', 0, index)

except ValueError:
    print('Substring not found')

print('End')
'''
rindex()  method
--------------------
It  is  same  as   rfind()  method  except  that  it  raises  error  but  not  -1  when  string  is  not  found
'''
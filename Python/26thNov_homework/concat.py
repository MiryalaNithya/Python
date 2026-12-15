'''Write  a  function  to  concatenate  strings  passed  to  the  function ? (Home  work)
1) tpl = ('Hyd' , 'is' , 'green' , 'city')
    ' ' . join(tpl) = 'Hyd  is  green city'
	
2) tpl = (1 , 2 , 3)
    '' . join(tpl)  raises  error
'''
def concat(*a):
    return ' '.join(a) if len(a) > 0 else ''
print(concat('Sankar', 'Dayal', 'Sarma'))  # Sankar Dayal Sarma
print(concat('Hyd', 'Is', 'Green', 'City'))
print(concat('Python', 'Is', 'A', 'Great', 'Language'))
print(concat())
print(concat('Python'))
#print(concat(1, 2, 3))

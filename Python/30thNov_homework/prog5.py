'''
Write  a  function  to  return  distinct  vowels  of  the  string  without  using  set

1) Let  input  be   RaMA  rAo
    What  is  the  output ?  ---> AO

2) Same  as   prog12a  with  minor  changes

3) What  does  'hyd' . upper()  do ? ---> Returns  'HYD'
'''
def   distinct_vowels(a):
	s=''
	v='aeiou'
	for i in a.lower():
		if i in v and i not in s:
			s+=i
	print(s)
a=input("Enter a string: ")
distinct_vowels(a)
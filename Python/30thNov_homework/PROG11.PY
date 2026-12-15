'''
Write  a  program  to  print  all  the  rotations  of  the  string

Let  input  be  SPACE    
What  are  the  outputs ?  --->  SPACE
										          PACES
												  ACESP
												  CESPA
												  ESPAC
'''
def rotate(s):
    for i in range(1,len(s)):
        a = s[i:] + s[:i]
        print(a)

s = input("Enter a string: ")
rotate(s)
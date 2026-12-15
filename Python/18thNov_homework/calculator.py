''''
Write  a  program  to  evaluate  expression  like  calculator

Input :  3 + 4 * 5 - 6 / 2 =

What  is  the  output ? --->  14.5

Iteration         a          op        b        result
------------------------------------------------------
     1                 3           +         4           7
     
	 2                7           *         5           35
	 
	 3                35         -          6           29
	 
	 4                29         /          2           14.5
	 
	 5                14.5      =          ----         -----
--------------------------------------------------------
Hint1:  Use  while  loop

Hint2:  Read  whole  expression  as  a  string
'''


s = input('Enter any expression terminated by =: ')
a = eval(s[0])
op = s[1]
i = 2

while op!= '=':
    b = eval(s[i])
    match op:

        case '+':
            a = a + b
        case '-':
            a = a - b
        case '*':
            a = a * b
        case '/':
            a = a / b
    i+=1
    op = s[i]
    i += 1

print('Result:', a)


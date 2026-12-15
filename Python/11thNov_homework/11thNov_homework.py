
# ============================================================
# 1. HOW TO IMPORT KEYWORD MODULE AND PRINT KWLIST
# ============================================================

import keyword
print(keyword.kwlist)        # List of all Python keywords (35 in current Python versions)
print(len(keyword.kwlist))   # 35
print(type(keyword.kwlist))  # <class 'list'>


# ============================================================
# 2. HOW TO READ FLOAT INPUT
# ============================================================

x = float(input('Enter float number : '))
print(type(x))
print(x)

# Input: 10.8
# input() reads: '10.8'
# float(input()) returns: 10.8

# Input: 25
# input() reads: '25'
# float(input()) returns: 25.0

# Input: 3+4j
# input() reads: '3+4j'
# float(input()) returns: ValueError

# Input: True
# input() reads: 'True'
# float(input()) returns: ValueError


# ============================================================
# 3. IDENTIFY THE ISSUE - bool(input())
# ============================================================

x = bool(input('Enter Boolean input : '))
print(type(x))
print(x)

# Input: True       input() reads: 'True'   bool() returns: True
# Input: False      input() reads: 'False'  bool() returns: True
# Input: Enter      input() reads: ''       bool() returns: False
# Input: 25         input() reads: '25'     bool() returns: True
# Input: 10.8       input() reads: '10.8'   bool() returns: True
# Input: Hyd        input() reads: 'Hyd'    bool() returns: True
# Input: Space      input() reads: ' '      bool() returns: True

# Output type: <class 'bool'>
# Note: bool() returns False only for an empty string among these inputs.


# ============================================================
# 4. HOW TO READ COMPLEX INPUT
# ============================================================

x = complex(input('Enter complex number : '))
print(type(x))
print(x)

# Input: 3+4j    -> (3+4j)
# Input: 4j      -> 4j
# Input: j       -> ValueError
# Input: 25      -> (25+0j)
# Input: 10.8    -> (10.8+0j)
# Input: True    -> ValueError
# Input: Ten     -> ValueError
# Input: 3+j4    -> ValueError
# Input: 3+4i    -> ValueError
# Input: 4j+3    -> (3+4j)


# ============================================================
# 5. TRICKY PROGRAM - eval()
# ============================================================

print(eval("    'hyd'   "))  # hyd

hyd = 'Sec'
print(eval('hyd'))           # Sec

sec = '25'
print(eval('sec'))           # 25

print(eval(sec))             # 25

cyb = 10.8
print(eval('cyb'))           # 10.8

#print(eval(cyb))             # TypeError: eval() argument must be a string, bytes or code object


# ============================================================
# 6. eval() WITH print()
# ============================================================

print(eval('print("Hyd")'))

# Output:
# Hyd
# None


# ============================================================
# 7. FIND OUTPUTS - bool() AND eval()
# ============================================================

print(bool('False'))       # True
print(eval('False'))       # False

print(bool(''))            # False
print(eval('  ""  '))      # Empty string

#print(eval(''))            # SyntaxError: invalid syntax

print(eval('  " "   '))    # One space

#print(eval(' '))           # SyntaxError: invalid syntax


# ============================================================
# 8. ADVANTAGE OF eval(input())
# ============================================================

x = eval(input('Enter any input : '))
print(type(x))
print(x)

# Input: 25
# Output: <class 'int'> 
#         25

# Input: 10.8
# Output: <class 'float'>
#         10.8

# Input: 3+4j
# Output: <class 'complex'>
#         (3+4j)

# Input: False
# Output: <class 'bool'>
#         False

# Input: None
# Output: <class 'NoneType'>
#         None

# Input: Hyd
# Output: NameError: name 'Hyd' is not defined

# Input: 'Hyd'
# Output: <class 'str'>
#         Hyd

# Input: [25, 10.8, 'Hyd']
# Output: <class 'list'>
#         [25, 10.8, 'Hyd']

# Note: eval() should not be used with untrusted input.


# ============================================================
# 9. BETTER APPROACH TO READ STRING INPUT
# ============================================================

a = input('Enter any string : ')
print(len(a))
print(a)

b = eval(input('Enter any string : '))
print(len(b))
print(b)

# Input for a: Hyd
# Output: 3
#         Hyd

# Input for b: 'Hyd'
# Output: 3
#         Hyd

# Input for b: Hyd
# Output: NameError: name 'Hyd' is not defined

# Conclusion: input() is the better and safer approach for strings.


# ============================================================
# 10. sep ARGUMENT DEMO PROGRAM
# ============================================================

a, b, c = 25, 10.8, 'Hyd'

print(a, b, c, sep=',')       # 25,10.8,Hyd
print(a, b, c, sep='\t')      # 25    10.8    Hyd
print(a, b, c, sep='---')     # 25---10.8---Hyd
print(a, b, c, sep='\n')      # 25
                               # 10.8
                               # Hyd
print(a, b, c)                # 25 10.8 Hyd

#print(a, b, c, separator=':') # TypeError: invalid keyword argument


# ============================================================
# 11. FIND OUTPUTS - sep AND end
# ============================================================

a, b, c = 25, 10.8, 'Hyd'

print(a, b, c, end='---') 
# 25 10.8 Hyd---

print(a, b, c, sep=',,,')
# 25,,,10.8,,,Hyd

print(a, b, c, sep=':::', end='\t\t\t')
# 25:::10.8:::Hyd (ends with 3 tabs)

print(a, b, c)
# 25 10.8 Hyd


# ============================================================
# 12. FIND OUTPUTS - EMPTY print()
# ============================================================

print('Hyd')  # Hyd
print()       # Empty line
print('Sec')  # Sec
print()       # Empty line
print('Cyb')  # Cyb


# ============================================================
# 13. PRINT COLLECTIONS
# ============================================================

l = [10, 20, 30, 40]
t = (10, 20, 30, 40)
s = {10, 20, 30, 40}

print(l, t, s)
# [10, 20, 30, 40] (10, 20, 30, 40) {10, 20, 30, 40}


# ============================================================
# 14. FORMATTING USING % OPERATOR
# ============================================================

a = 25
b = '%f' % a
print(b)          # 25.000000
print(type(b))    # <class 'str'>

x = 10.8
y = '%i' % x
print(y)          # 10
print(type(y))    # <class 'str'>

m = [10, 20, 15, 18]
n = '%s' % m
print(n)          # [10, 20, 15, 18]
print(type(n))    # <class 'str'>


# ============================================================
# 15. FLOAT FORMATTING USING % OPERATOR
# ============================================================

a = 10.9274

print('%8.2f' % a)    #    10.93
print('%9.1f' % a)    #      10.9
print('%10.3f' % a)   #     10.927
print('%.2f' % a)     # 10.93
print('%.6f' % a)     # 10.927400
print('%f' % a)       # 10.927400
print('%g' % a)       # 10.9274


# ============================================================
# 16. STRING FORMATTING USING % OPERATOR
# ============================================================

a = 'Hyd'

print('%7s' % a)    #     Hyd
print('%-7s' % a)   # Hyd    
print('%2s' % a)    # Hyd
print('%s' % a)     # Hyd

print('%s', a)      # %s Hyd

# print('%s' a)     # SyntaxError: invalid syntax
# print('%s', %a)   # SyntaxError: invalid syntax

print(a)            # Hyd


# ============================================================
# 17. LIST FORMATTING USING % OPERATOR
# ============================================================

a = [10, 20, 30, 40]

print('%s' % a)     # [10, 20, 30, 40]
print('%s', a)      # %s [10, 20, 30, 40]

# print('%s' a)     # SyntaxError: invalid syntax
# print('%s', %a)   # SyntaxError: invalid syntax
# print('%l' % a)   # ValueError: unsupported format character 'l'

print(a)            # [10, 20, 30, 40]


# ============================================================
# 18. MULTIPLE VALUES USING % OPERATOR
# ============================================================

a = 25
b = 10.9274
c = 'Hyd'

print('%d    %f    %s' % (a, b, c))
# 25    10.927400    Hyd

print('%i    %g    %s' % (a, b, c))
# 25    10.9274    Hyd

print('%s    %s    %s' % (a, b, c))
# 25    10.9274    Hyd

print('%d    %g    %s', a, b, c)
# %d    %g    %s 25 10.9274 Hyd

# print('%d    %g      %s' a, b, c)
# SyntaxError: invalid syntax

# print('%d    %g    %s' , %(a, b, c))
# SyntaxError: invalid syntax

# print('%d    %g    %s' % a % b % c)
# TypeError: not enough arguments for format string

print('%d' % a, '%f' % b, '%s' % c)
# 25 10.927400 Hyd


# ============================================================
# 19. F-STRING CONVERSION
# ============================================================

x = 25
y = F'{x}'
print(y)            # 25
print(type(y))      # <class 'str'>

x = 10.8
y = F'{x}'
print(y)            # 10.8
print(type(y))      # <class 'str'>

x = [10, 20, 30, 40]
y = F'{x}'
print(y)            # [10, 20, 30, 40]
print(type(y))      # <class 'str'>


# ============================================================
# 20. F-STRING EXPRESSIONS
# ============================================================

a, b, c = 25, 10.8, 'Hyd'

print(F'{a} \t {b} \t {c}')
# 25     10.8     Hyd

print(F'a = {a} \t b = {b} \t c = {c}')
# a = 25     b = 10.8     c = Hyd

print(F'{a=} \t {b=} \t {c=}')
# a=25     b=10.8     c='Hyd'

print(F'{a:} \t {b:} \t {c:}')
# 25     10.8     Hyd

print('a = {a} \t b = {b} \t c = {c}')
# a = {a}     b = {b}     c = {c}

print(F'a = a \t b = b \t c = c')
# a = a     b = b     c = c

# print(F'{x =} \t {y =} \t {z =}')
# NameError: name 'x' is not defined
# Assuming x, y and z were not previously defined.


# ============================================================
# 21. F-STRING WIDTH FORMATTING
# ============================================================

x = 9247

print(x)          # 9247
print(F'{x}')     # 9247
print(F'{x:7}')   #    9247
print(F'{x:07}')  # 0009247


# ============================================================
# 22. F-STRING FLOAT FORMATTING
# ============================================================

x = 123.9274

print(x)              # 123.9274
print(F'{x:8.2f}')    #   123.93
print(F'{x:9.1f}')    #     123.9
print(F'{x:10.3f}')   #    123.927
print(F'{x:.2f}')     # 123.93
print(F'{x:.6f}')     # 123.927400
print(F'{x}')         # 123.9274


# ============================================================
# 23. TRICKY F-STRING - CURLY BRACES
# ============================================================

x = 25

print(F'{x}')                 # 25
print(F'{{x}}')               # {x}
print(F'{{{x}}}')             # {25}
print(F'{{{{x}}}}')           # {{x}}
print(F'{{{{{x}}}}}')         # {{25}}
print(F'{{{{{{x}}}}}}')       # {{{x}}}
print(F'{{{{{{{x}}}}}}}')     # {{{25}}}
print(F'{{{{{{{{x}}}}}}}}')   # {{{{x}}}


# ============================================================
# END OF PYTHON FIND OUTPUTS
# ============================================================

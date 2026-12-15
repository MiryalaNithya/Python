# F-string braces concept

x = 25

print(F'{x}')              # 25
print(F'{{x}}')            # {x}
print(F'{{{x}}}')          # {25}
print(F'{{{{x}}}}')        # {{x}}
print(F'{{{{{x}}}}}')      # {{25}}
print(F'{{{{{{x}}}}}}')    # {{{x}}}
print(F'{{{{{{{x}}}}}}}')  # {{{25}}}
print(F'{{{{{{{{x}}}}}}}}') # {{{{x}}}}

# Takeaways:

# 1) When 'x' is in an even number of braces, 'x' itself is printed.

# 2) When 'x' is in an odd number of braces, the value of 'x' is printed.

# 3) Every pair of braces {{ or }} prints one literal brace.

# 4) Even number of braces:
#    Number of printed braces on each side = Number of braces // 2

# 5) Odd number of braces:
#    Number of printed braces on each side = (Number of braces - 1) // 2

# 6) In f-strings, single braces {} are used for expression evaluation.
#    Double braces {{ }} are used to print literal curly braces.



a = 'Hyd  is  green  city'
print(a)    
# Hyd  is  green  city

b = 'Hyd  is  "green"  city'
print(b)
# Hyd  is  "green"  city

c = 'Hyd  is  \'green\'  city'
print(c)
# Hyd  is  'green'  city

#print('Hyd  is  ' green  '  city')

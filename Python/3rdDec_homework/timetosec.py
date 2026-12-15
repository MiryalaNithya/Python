'''
Write  a  function  to  convert  time  string  into  seconds

1) Let  input  be  15 : 38 : 46
   What  is  the  output ? ---> 15 * 3600 + 38 * 60 + 46

2) What  is  the  range  of  hours ?  ---> 0  to  23
    What  is  the  range  of  minutes ? ---> 0  to  59
    What  is  the  range  of  seconds ?  ---> 0  to  59
'''
def eval(a):
    b = a.split(':')
    s = 0

    s = int(b[0])*3600 + int(b[1])*60 + int(b[2])

    return s


a = input("Enter the format: ")
b = eval(a)
print(b)
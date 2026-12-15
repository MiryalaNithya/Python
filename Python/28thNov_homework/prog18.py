'''
18) Write  a  function  to  convert  binary  number  to  decimal  number
       Input :  110101
       Output :  53

       Input :  12010
       Output : Invlaid  binary  number (due  to  2)
'''

def bin_to_dec(n):
    d = 0
    p = 0

    while n > 0:
        r = n % 10

        if r != 0 and r != 1:
            return "Invalid binary number"

        d = d + r * (2 ** p)
        p = p + 1
        n = n // 10

    return d


n = int(input("Enter a binary number: "))
print(bin_to_dec(n))
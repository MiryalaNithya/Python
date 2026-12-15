s = 0
ctr = 0

while True:
    try:
        n = eval(input("Enter a value: "))
        s += n
        ctr += 1
    except EOFError:
        break

if ctr != 0:
    print("Average =", s / ctr)
else:
    print("No inputs entered")
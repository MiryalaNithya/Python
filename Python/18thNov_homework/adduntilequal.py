n = 21

while n > 1:
    u = int(input("How many matchsticks would you like to pick(1,2,3 or 4)?: "))

    if u < 1 or u > 4:
        print("Input cannot be >4 nor <1, Reenter : ")
        continue

    c = 5 - u

    print(f"Computer picks {c} matchsticks")

    n = n - u - c


print("Computer wins!")

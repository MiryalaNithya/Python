def series(n):
    s = 1

    for i in range(1, n):
        if i % 2 == 1:
            s = s - 1 / (2 * i)
        else:
            s = s + 1 / (2 * i)

    return s

n = int(input("Enter number of terms: "))
print("Sum =", series(n))
units = int(input("Enter units: "))

match units // 100:
    case 0:
        bill = units * 3.00

    case 1:
        bill = 100 * 3.00 + (units - 100) * 3.50

    case 2 | 3:
        bill = 100 * 3.00 + 100 * 3.50 + (units - 200) * 4.00

    case 4 | 5 | 6:
        bill = 100 * 3.00 + 100 * 3.50 + 200 * 4.00 + (units - 400) * 4.50

    case _:
        bill = 100 * 3.00 + 100 * 3.50 + 200 * 4.00 + 300 * 4.50 + (units - 700) * 5.00

print("Bill amount:", bill)
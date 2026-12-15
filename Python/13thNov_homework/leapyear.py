try:
    year = int(input("Enter a 4-digit year: "))

    if year % 400 == 0:
        print("Leap year")
    else:
        if year % 4 == 0 and year % 100 != 0:
            print("Leap year")
        else:
            print("Not a leap year")

except:
    print("Invalid input")
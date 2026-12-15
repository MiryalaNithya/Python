try:
    x, y = eval(input("Enter a tuple of (x co-ordinate, y co-ordinate): "))

    if x > 0 and y > 0:
        print("1st Quadrant")
    elif x < 0 and y > 0:
        print("2nd Quadrant")
    elif x < 0 and y < 0:
        print("3rd Quadrant")
    elif x > 0 and y < 0:
        print("4th Quadrant")
    elif x != 0 and y == 0:
        print("X-axis")
    elif x == 0 and y != 0:
        print("Y-axis")
    else:
        print("Origin")

except:
    print("Invalid input")


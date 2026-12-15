try:
    n = int(input("Enter any digit (0 - 9): "))

    if n >= 0:
        if n <= 9:
            if n == 0:
                print("Zero")
            else:
                if n == 1:
                    print("One")
                else:
                    if n == 2:
                        print("Two")
                    else:
                        if n == 3:
                            print("Three")
                        else:
                            if n == 4:
                                print("Four")
                            else:
                                if n == 5:
                                    print("Five")
                                else:
                                    if n == 6:
                                        print("Six")
                                    else:
                                        if n == 7:
                                            print("Seven")
                                        else:
                                            if n == 8:
                                                print("Eight")
                                            else:
                                                if n == 9:
                                                    print("Nine")
        else:
            print("Not a digit")
    else:
        print("Not a digit")

except:
    print("Invalid input")
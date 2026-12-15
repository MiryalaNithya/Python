try: 
    import math
    r = eval(input("Enter radius:"))
    volume = 4/3 * math.pi*r**3
    print(F'Volume: {volume:.2f}')
except :
    print("Invalid input. Please enter numeric values")
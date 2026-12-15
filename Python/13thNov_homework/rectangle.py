try:
    l = eval(input("Enter length of rectangle:"))
    b= eval(input("Enter breadth of rectangle:"))
    area = l*b
    perimeter = 2*(l+b)
    print(f"Area : {area:.2f}")
    print(f"Perimeter : {perimeter:.2f}")
except :
    print("Invalid input. Please enter numeric values for length and breadth.")
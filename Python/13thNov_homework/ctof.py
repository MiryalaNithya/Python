'''
Write  a  program  to  convert  celsius  temperature  to  farenheit  and  vice-versa

1) What  is  the  formula  to  convert  celsius  to  farenheit ? ---> 1.8 * temp + 32

2) What  is  the  formula  to  convert  farenheit  to  celsius ?  ---> (temp - 32) / 1.8

'''
try:
   
    choice = int(input("Enter 1 to convert celsius to farenheit or Enter 2 fahrenheit temperature "))

    if choice == 1:
        temp = float(input("Enter Celsius temperature: "))
        F = 1.8 * temp + 32
        print(f"Fahrenheit equivalent : {F:.2f}")
    else:
        if choice == 2:
            temp = float(input("Enter Fahrenheit temperature: "))
            C = (temp - 32) / 1.8
            print(f"Celsius equivalent : {C:.2f}")
        else:
            print("Invalid choice")

except:
    print("Invalid input")


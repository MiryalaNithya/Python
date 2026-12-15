try:
	P = eval(input("Enter Principle:"))
	T = eval(input("Enter Time:"))
	R = eval(input("Enter Rate:"))
	SI = (P * T *R)/100
	CI = (P*((1+(R/100))**T)) -P
	print(F'Simple Interest :{SI:.2f}')
	print(F'Compound Interest :{CI:.2f}')
except :
    print("Invalid input. Please enter numeric values ")
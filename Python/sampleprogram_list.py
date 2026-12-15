a=[1,"Nithya",3.14,True]
print(a)
print("Iterate without using indexes")
for x in a:
    print(x)

print("\nIterate using indexes")
for i in range(len(a)):
    print(a[i])

print("Iterate through the list in reverse order")
for i in range(1, len(a) + 1):
    print(a[-i])

print("Reverse the list using slice")
print(a[::-1])





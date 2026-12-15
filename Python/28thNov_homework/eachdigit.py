'''
Write  a  program  to  print  each  digit  of  the  number  in  words

Let  input  be  9247
What  is  the  output ?  ---> Nine  Two  Four  Seven
'''
def  words(str):
    for i in range(len(str)):
        if str[i] == '0':
            print("Zero", end=" ")
        elif str[i] == '1':
            print("One", end=" ")
        elif str[i] == '2':
            print("Two", end=" ")
        elif str[i] == '3':
            print("Three", end=" ")
        elif str[i] == '4':
            print("Four", end=" ")
        elif str[i] == '5':
            print("Five", end=" ")
        elif str[i] == '6':
            print("Six", end=" ")
        elif str[i] == '7':
            print("Seven", end=" ")
        elif str[i] == '8':
            print("Eight", end=" ")
        elif str[i] == '9':
            print("Nine", end=" ")
        i+=1
str=input("Enter a number: ")
words(str)

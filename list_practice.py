# # # # # l=[]
# # # # # a = [4, 9, 10, 16, 20, 25, 30, 36, 40, 49]
# # # # # for i in a:
# # # # #     x=int(i**0.5)
# # # # #     if x*x==i:
# # # # #         l.append(i)
# # # # # print(l)

# # # # # l=[]
# # # # # a=[2, 5, 8, 10, 12, 15]
# # # # # for i in a:
# # # # #     if i%10==5:
# # # # #         l.append(i)
# # # # # print(l)

# # # # # l = []
# # # # # a = [51, 25, 500, 63, 512, 80, 59, 105]

# # # # # for i in a:
# # # # #     if str(i)[0] == '5':
# # # # #         l.append(i)

# # # # # print(l)


# # # # # l = []
# # # # # a = [121, 345, 454, 567, 787, 909, 123]
# # # # # for i in a:
# # # # #     if str(i) == str(i)[::-1]:
# # # # #         l.append(i)

# # # # # print(l)
# # # # # a='123'
# # # # # s=0
# # # # # for i in a:
# # # # #     s+=i
# # # # # print(s)

# # # # a = [123, 45, 111, 89, 234, 56]
# # # # l=[]
# # # # for i in a:
# # # #     s=0
# # # #     i=str(i)
# # # #     for j in i:
# # # #         s+=int(j)
# # # #     if s>10:
# # # #         l.append(int(i))
# # # # print(l)

# # # # a = [123, 45, 111, 89, 234, 56]
# # # # l=[]
# # # # for i in a:
# # # #     s=0
# # # #     i=str(i)
# # # #     for j in i:
# # # #         s*=int(j)
# # # #     if s>10:
# # # #         l.append(int(i))
# # # # print(l)


# # # # a = [12, 123, 4567, 89, 567, 1000, 999, 5]
# # # # l=[]
# # # # for i in a:
# # # #     if len(str(i))==3:
# # # #         l.append(i)
# # # # print(l)

# # # # def prime(n):
# # # #     if n==1:
# # # #         return 0
# # # #     for i in range(2,n//2+1):
# # # #         if n%i==0:
# # # #             return False
# # # #             break
# # # #     return True


# # # # a = [2, 4, 5, 9, 11, 15, 17, 21, 23, 29]
# # # # l=[]
# # # # for i in a:
# # # #     if prime(i)==False:
# # # #         l.append(i)
# # # # print(l)

# # # a = [6, 10, 12, 28, 15, 496, 20]
# # # l = []

# # # for i in a:
# # #     s = 0
# # #     for j in range(1, i):
# # #         if i % j == 0:
# # #             s += j

# # #     if s == i:
# # #         l.append(i)

# # # print(l)

# # # a = [153, 123, 370, 45, 371, 407, 200]
# # # l=[]
# # # for i in a:
# # #     s=0
# # #     i=str(i)
# # #     for j in i:
# # #         s+= (int(j)**3)
# # #     if s==int(i):
# # #         l.append(int(i))
# # # print(l)


# # a = [12, 18, 21, 24, 25, 36, 42]
# # l=[]
# # for i in a:
# #     s=0
# #     i=str(i)
# #     for j in i:
# #         s+=int(j)
# #     if int(i)%int(s)==0:
# #         l.append(int(i))
# # print(l)

# # a = [123, 456, 321, 789, 135, 987, 246]
# # l = []

# # for i in a:
# #     i = str(i)
# #     c = 0

# #     for j in range(len(s)-1):
# #         if int(s[j]) < int(s[j+1]):
# #             c += 1

# #     if c == len(s)-1:
# #         l.append(i)

# # print(l)

a = [121, 234, 355, 678, 909, 123, 112, 666]
l=[]
for i in a:
    i=str(i)
    for j in i:
        if int(j)%2==0:
            l.append(int(i))
            break
print(l)

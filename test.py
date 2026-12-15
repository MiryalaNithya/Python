# # a = ['Python', '123', 'Hello45', '789', 'Data', 'A1B2']

# # l = []
# # for i in a:
# #     alpha = False
# #     digit = False

# #     for j in i:
# #         if j.isalpha():
# #             alpha = True
# #         if j.isdigit():
# #             digit = True

# #     if alpha and digit:
# #         l.append(i)

# # print(l)



# # a = ['Education', 'Python', 'Idea', 'Sky', 'Orange']
# # l=[]
# # for i in a:
# #     v = 0
# #     low = 0
# #     for j in i:
# #         if j in 'AEIOUaeiou':
# #             v += 1
# #         elif j.isalpha():
# #             low += 1

# #     if v > low:
# #         l.append(i)

# # print(l)

# # a = ['Education', 'Python', 'Idea', 'Sky', 'Orange']

# # l = []
# # for i in a:
# #     v = 0
# #     c = 0
# #     for j in i:
# #         if j in 'AEIOUaeiou':
# #             v += 1
# #         elif j.isalpha():
# #             c += 1

# #     if v < c:
# #         l.append(i)

# # print(l)



# a = ['Python', 'A12B', 'Hello5', '123', 'Data45', 'SQL']
# l = []
# for i in a:
#     c=0
#     for j in i:
#         if j.isupper():
#             c+=1
#     if c>=2:
#         l.append(i)
# print(l)


# a = ['bookkeeper', 'apple', 'coool', 'banana', 'hellooo']

# l = []
# for i in a:
#     c = 1
#     for j in range(len(i)-1):
#         if i[j] == i[j+1]:
#             c += 1
#         else:
#             c = 1

#         if c > 2:
#             l.append(i)
#             break

# print(l)



a = ['Python', 'Data123', 'Hello', 'A1B', 'SQL', '456']
l = []
for i in a:
    c=0

    for j in i:
        if  j.isdigit():
            c+=1
    if c==0:
        l.append(i)
print(l)



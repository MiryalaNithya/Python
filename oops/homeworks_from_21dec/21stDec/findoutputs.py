# # Identify  error  (Home work)
# class   c1:
# 	def  m1(self):
# 		pass
# class   c2:
#         pass
# # class   c3: #Error



# # Find  outputs  (Home  work)
# class   c1:
# 	pass
# # End  of  the  class
# a = c1()
# print(id(a)) #address of class c1
# print(type(a)) #<class '__main__.c1'>
# print(a . __dict__) #{}
# print(a)# <__main__.c1 object at 0x0000010FECE7F290>
# del  a
# # print(a) #Error

# #  Find  outputs  (Home  work)
# def   m1():
# 		print('Function')
# class   c1:
# 	def   m1(self):
# 		print('1st  method')
# 	def   m1(self):
# 		print('2nd  method')
# 	def   m1(self):
# 		print('3rd  method')
# # End  of  class  c1
# a = c1()
# a . m1() # 3rd method
# m1()  #"Function"



# #  Find  outputs  (Home  work)
# class   c1:
# 	def   m1(self):
# 		print('No  argument  method')
# 	def   m1(self , x):
# 		print('Single  argument  method : ' , x)
# 	def   m1(self , x , y):
# 		print('Two  argument  method : ' , x , y)
# # End  of  class  c1
# a = c1()
# a . m1(10 , 20) # Two  argument  method : 10 20
# # a . m1(30) #Error
# # a . m1() #Error



# #  Find  outputs  (Home  work)
# class   c1:
# 	def   m1(self):
# 		print('No  argument  method')
# 	def   m1(self , x):
# 		print('Single  argument  method : ' , x)
# 	def   m1(self , x = 1  , y = 2):
# 		print('Two  argument  method : ' , x , y)
# # End  of  class  c1
# a = c1()
# a . m1(10 , 20) # Two  argument  method : 10 20
# a . m1(30) # Two  argument  method : 30 2
# a . m1() # Two  argument  method : 1 2



# # Find  outputs  (Home  work)
# class   c1:
# 	def   m1(self):
# 		print('Method  of  first  c1  class')
# class   c1:
# 	def   m1(self):
# 		print('Method  of  second  c1  class')
# class   c1:
# 	def   m1(self):
# 		print('Method  of  third  c1  class')
# a = c1()
# a . m1() #Method  of  third  c1  class



# # Find  outputs  (Home  work)
# class   c1:
# 	def   m1(self):
# 		print('Method  of  first  c1  class')
# class   c1:
# 	def   m1(self):
# 		print('Method  of  second  c1  class')
# class   c1:
# 	pass
# a = c1()
# # a . m1() #Error


#  Find  outputs (Home  work)
class  c1:
        pass
# End  of  class
a = c1()
print(a .__dict__) #{}
a . x = 10
print(a .__dict__)#{'x':10}
a . y = 20
print(a .__dict__) #{'x':10,'y':20}
a . x = 30
print(a .__dict__) #{'x':30,'y':20}
a . y = 40
print(a .__dict__) #{'x':30,'y':40}
del  a . x
print(a .__dict__)#{'y':40}
del  a . y
print(a .__dict__)#{}
del   a
# print(a .__dict__)
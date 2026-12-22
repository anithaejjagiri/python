# Find  outputs  (Home  work)
class   c1:
	pass
# End  of  the  class
a = c1()
print(id(a))#address of obj a 1000
print(type(a))#<class '__main__.c1'>
print(a . __dict__)#converts obj a to dict
print(a)#{}
del  a
print(a)#error
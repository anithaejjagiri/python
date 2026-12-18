#Find  outputs (Home  work)
a = 10
def   f1():
	b = 40
	#2nd execution with increament
	print('a : ' , a)#11
	print('b : ' , b)#40
	print('c : ' , c)#31
	print()
# End  of  f1()  function
b = 20
def    f2():
	a = 50
	#3rd execution
	print('a : ' , a)#50
	print('b : ' , b)#22
	print('c : ' , c)#32
# End  of  f2()  function
c = 30
#first this below 3 stmts execute
print('a : ' , a)#10
print('b : ' , b)#20
print('c : ' , c)#30
print()
a +=  1
b +=  1
c +=  1
f1()
a +=  1
b +=  1
c +=  1
f2()
print('Bye')#bye
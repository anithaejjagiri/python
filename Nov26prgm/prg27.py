# Find outputs (Home  work)
def  f1():
	a = 20
	global   a #error
	print(a)
	print(globals()['a'])
	a = 30
	globals()['a'] = 40
#  End  of  f1()   function
a = 10
print(a)#10
a += 1
f1()
print(a)
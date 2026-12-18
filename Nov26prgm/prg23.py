# Find outputs (Home  work)
def  f1():
	global   a
	a = 10
	print(a)#10
	a = 20
def  f2():
	global  a
	print(a)#20
	a = 30
def  f3():
	print(a)#30
	globals()['a'] = 40
# End  of  the  function
f1()
f2()
f3()
print(a)#40
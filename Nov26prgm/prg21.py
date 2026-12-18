# Find outputs (Home  work)
def  f1():
	global  a
	a = 20
	print(a)#20
	print(globals()['a'])#20
	a = 30
# End of the function
a = 10
print(a)#10
f1()
print(a)#30
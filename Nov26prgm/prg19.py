# Find outputs (Home  work)
def  f1():
	a = 40
	b = 50
	c = 60
	print(a , b , c)#40,50,60
	dict = globals()#
	print(dict['a'] , dict['b'] , dict['c'])#10,20,30
	dict['a'] = 100
	dict['b'] = 200
	dict['c'] = 300
def  f2():
	print(a , b , c)#100,200,300
# End  of  f2  function
a = 10
b = 20
c = 30
f1()
f2()
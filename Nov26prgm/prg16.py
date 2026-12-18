# Find  outputs  (Home  work)
def   f1():
	a = 20
	print(a)#20 2nd
	dict = globals()#here 11
	print(dict['a'])#20
	a = 30 #local a
	dict['a'] = 40 #global a changed to 40 
#  End  of  f1()  function
a = 10
print(a)#10 1st
a += 1
f1()
print(a)#40 last
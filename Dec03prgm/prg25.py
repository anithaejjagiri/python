# Modify  following  program  with  rindex()  method
try:
	a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'
	index =len(a)
	while  True:
		
		index = a . rindex('is' ,0, index + 1)
		print(index)
except:
	print('End')


'''
rindex()  method
--------------------
It  is  same  as   rfind()  method  except  that  it  raises  error  but  not  -1  when  string  is  not  found'''
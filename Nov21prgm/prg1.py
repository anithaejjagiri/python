'''
Modify  following   program  with  walrus  operator
Hint:  Combine  lines  6  and   8  to a  single  line  with   walrus  operator
'''
sum =  ctr = 0
while  True:
	try:
		x = eval(input('Enter input  (ctrl + z  to  stop)  :  '))  
		sum += x 
		ctr +=1  
	except  EOFError:
		try:
			print('Average : ' , sum / ctr)  
			exit()
		except  ZeroDivisionError:
			print('Enter  at  least  one  input')
	except  NameError , TypeError:
		print('Input  cannot  be  string')
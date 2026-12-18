'''def  table(n):
	for i in range(1,11):
		print(f" {n}*{i}={n*i}")
		 #How  to  print  first  10  rows  of  table 
# End  of  the  function
if __name__=='__main__':
	n=int(input('enter table num:')) #How  to  read  table  number
	table(n) #How  to  print  the  table'''
	
	


'''
Modify  following  program  with  walrus  operator

Hint:  Combine  lines  7 , 8  and  10  to  a  single  line  with  walrus  operator
'''
a = 'Hyd is green city. Hyd is hitec city. Hyd is his cityi'
index = -1
while  (index:= a . find('is' , index + 1)) != -1:
	print(index)
	index = a . find('is' , index + 1)
print('End')



'''
Write  a  function  to  print  mathematical  table  of  a  number

Let  input  be  7,
What  is  the  output ?  --->  7 * 1 = 7
                       						 7 * 2 = 14
			  								 7 * 3 = 21
												 .....
											 7 * 10 = 70
'''
def  table(n):
	for i in range(1,11):
		print(f" {n}*{i}={n*i}")
		 #How  to  print  first  10  rows  of  table 
# End  of  the  function
n=int(input('enter table num:')) #How  to  read  table  number
table(n) #How  to  print  the  table

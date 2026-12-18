'''
Write  a  program  to  print  all  the  rotations  of  the  string

Let  input  be  SPACE    
What  are  the  outputs ?  --->  SPACE
										          PACES
												  ACESP
												  CESPA
												  ESPAC
'''
def  rotate(n):
	for i in range(len(n)):
		x=n[i:]+n[:i]
		print(x)
	#How  to  print  all  the  rotations  of  string
#	End  of  the  function
n=input('enter str:') #How  to  read  a  string
rotate(n) #How  to  call  rotate()  function
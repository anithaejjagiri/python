n=int(input('Enter number of lines:'))
s=n-1
for i in range(1,n+1):
	print(''*s ,end='')
	for j in range(i):
		print(chr(65+j),end='')
	print()
	s-=1
	
		

	




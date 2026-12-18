'''n=int(input('Enter value to be searched:'))
a=0
b=1
while a<n:
	a,b=b,a+b
if a==n:
	print('Found')
		#break #if a==n,prints found ,executes break stop the loop.The while else does not exute
#a,b=b,a+b
else:
	print('not found')'''
	
	
	
	
	
'''without break
	When a becomes 21:
1. a == n becomes True.
2. It prints Found.
3. But there is no break.
4. The loop continues.
5. Eventually, a becomes 34.
6. 34 <= 21 is False.
7. The else block executes.'''


n=int(input('Enter value to be searched:'))
a=0
b=1
while a<=n:
	if a==n:
		print('Found')
		break #if a==n,prints found ,executes break stop the loop.The while else does not exute
	a,b=b,a+b
else:
	print('not found')
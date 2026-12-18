x=int(input('Enter value of x:'))
print('Fibonacci Series')
a=0
b=1

while a<=x:
	print(a)
	#c=a+b
	a,b=b,a+b
	#b=c
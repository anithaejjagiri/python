'''
Write  a  program  to  print  first  'n'  terms  of  fibonacci  series

Let  'n'  be  6

What  is  the  output ?  --->  First  6  terms  i.e.  0 , 1  , 1 ,  2 , 3 , 5
'''

n=int(input('Enter value of x:'))
print('Fibonacci Series')
a=0
b=1
for x in range(n):
	print(a)
	a,b=b,a+b
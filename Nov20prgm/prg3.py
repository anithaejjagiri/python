a=eval(input('enter any list:'))
while True:
	b=input('enter the element to be searched:')
	for i in range(len(a)):
		if b==a[i]:
			print('found at index:',i)
			
			break
	else:
		print('not found')
	c=input('would you like to search for another element (y/n) ?:')

	if c in 'Nn':
		break
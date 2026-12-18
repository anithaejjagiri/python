a = eval(input('Enter  1st  list  :  '))
b = eval(input('Enter  2nd  list  :  '))
c = []
print('index based for loop')
for i in range(len(a)):
	c.append(a[i]+b[i])
	print(c,end=' ')
print('for each loop')
'''for x in a:
	print(,end='  ')--->not possible'''
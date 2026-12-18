#  Find  outputs (Home  work)
a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
for  x , y , *z in  a:
	print(x , y ,	z , sep = '...') 
print()	
'''10...20...[]
30...40...[50]
60...70...[80, 90]'''
for  x , *y , z in  a:
	print(x , y ,	z , sep = '...') 
print()	
'''10...[]...20
30...[40]...50
60...[70, 80]...90
'''
for  *x , y , z in  a:
	print(x , y ,	z , sep = '...') 
print()	
'''
[]...10...20
[30]...40...50
[60, 70]...80...90
'''
'''for  *x , y , *z in  a: 
	print(x , y ,	z , sep = '...')#error'''
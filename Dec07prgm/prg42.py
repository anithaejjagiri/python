'''
Write  a  function  to  return  a  list  of  +ve  values , -ve  values  and  0's  in  a  list

					     
Input  list --->  [-10 , 20 , 0 , -40 , 0 , 50 , -60]

Output  list : [2 , 3 , 2]
'''				        
def  count(a):
	p=n=z=0
	for x in a:
		if x>0:
			p+=1
		elif x<0:
			n+=1
		else:
			z+=1
	return [p,n,z]
a=eval(input('enter list:'))
b=count(a)
print('Number  of  +ve  elements : ' , b[0])
print('Number  of  -ve  elements : ' , b[1])
print('Number  of  zeroes : ' , b[2])
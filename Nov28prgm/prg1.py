'''
Write  a  function  to  determine  sum  of  digits  of  the  number

What  is  the  sum  of  digits  for  9247 ?  --->  22
'''
def  sod(n):
	sum=0
	for ch in n:
		sum+=int(ch)
	return (sum)
		
	#return  sum  of  the  digits  of  number  'n'
# End  of  the  function
n=input('enter num:')#How  to  read  a  number
a=sod(n) #How  to  obtain  sum  of  the  digits
print(a) #How  to  print  the  result



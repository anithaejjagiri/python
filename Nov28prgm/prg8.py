# Write  a  function  which  returns  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
'''def  has_duplicates(n):
	#count=0
	for i in n:
		#count=count+i
		if n.count(i)>1:
			return  True 
	return False #if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
# End  of  the  function
n=eval(input('enter list:'))  #How  to  read  list
a=has_duplicates(n) #How  to  call  has_duplicates()  function
print(a) #How  to  print  the  result  i.e. True / False'''


def  has_duplicates(n):
	
		if len(n)!=len(set(n)):
			return  True
		return False
	
n=eval(input('enter list:'))  #How  to  read  list
a=has_duplicates(n) #How  to  call  has_duplicates()  function
print(a) #How  to  print  the  result  i.e. True / False



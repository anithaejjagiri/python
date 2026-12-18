''''
Write  three  functions:
a) first_element() :  Return  first  element  of  the  list  and  None  if  list  is  empty

b) last_element() :  Return  last  element  of  the  list  and  None  if  list  is  empty

c) middle_list() :  Return  list  of  all  elements  except  first  and  last  elements,  
						    return  None  if  list  is  empty   and  
							return  empty  list  if  list  has  two  elements
'''
def  first_element(n):
	if n!=[]:
		#for i in range(len(n)): 
		return n[0] #How  to  return  first  element  of  the  list  and  None  if  list  is  empty
def  last_element(n):
	if n!=[]:
		return n[-1]
		#i#for i in n: #
			#return n[-1] #How  to  return  last  element  of  the  list  and  None  if  list  is  empty		
def  middle_list(n):
	if n!=[]:
		#for i in n: #
		return n[1:-1] #How  to  return  list  of  all  the  elements  except  first  and  last  elements , 
		#return  None  if  list  is  empty  and 
		#return  empty  list  if  list  has  two  elements
# End  of  the  function
n=eval(input('enter list:')) #How  to  read  list
a=first_element(n) #
b=last_element(n) 
c=middle_list(n) #How  to  call  first_element()  function
#How  to  call  last_element()  function
#How  to  call  middle_element()  function
print(a,b,c,sep=' ') #How  to  print  the  results
'''
Write  a  function  to  return  first  two  and  the  last  two  characters  of  the  string
Return  an  empty  string  if  string  has  less  than  four  characters

1) Let  input  be  PYTHON
    What  is  the  output ?  ---> PYON

2) Let  input  be  Hyd
    What  is  the  output ?  --->  Nothing
'''
def  first_last(n):
	if len(n)>=4: 
		x=n[:2]+n[-2:]#How  to  return  first  two  and  last  two  characters  of  the  string  and 
		return x
	else: 
		return ' ' #empty  string  if  string  has  <  4  characters
# End  of  the  function	
n=input('enter str:') #How  to  read  a  string
print(first_last(n)) #How  to  call  first_last()  function
#How  to  print  the  result
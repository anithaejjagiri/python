'''
Write  a  function  to  concatenate  two  strings  separated  by  space  but  swap  first  two
characters  of  the  two  strings.
Assume  that  each  string  has  a   minimum  of  two  characters

Let  inputs  be  Java  and  Python
What  are  the  outputs ?  --->  Pyva<space>Jathon
'''
def  concat(a,b):
	x=a[:2]+b[2:] 
	y=b[:2]+a[2:]
	return x,y #How  to  return  the  result  (or)  message
# End  of  the  function	
a=input('enter str:') #How  read  1st  string
b=input('enter str:') #How  read  2nd  string
print(concat(a,b)) #How  to  call  concat()  function
#How  to  print  the  result
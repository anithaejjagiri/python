# Write  a  function  for  string  length  without  using  len()  function
def  length(n):
	count=0 #How  to  return  string  length  without  len()  function
	for ch in n:
		count=count+1
	return count
	
# length('Hyd')  --->
n=input('enter string:') #How  to  read  string
a=length(n)
print(a) #How  to  print  string  length
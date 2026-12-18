'''
Write  a  program  to  print  characters  at  even  and  odd  indexes  without  slice

							 0      1      2      3     4     5     6      7
Let  input  be        R      a     m      a             R     a      o

odd =  '' + 'a' + 'a' + 'R' + 'o' 
even = ''  + 'R' + 'm' + ' ' + 'a'
'''
def  even_odd(n):
	even=''
	odd=''
	for i in range(len(n)):
		
		if i%2==0:
			even=even+n[i]
	
	#for j in range(len(n)):
		
		else: #if i%2!=0:
			odd=odd+n[i]
	return even,odd
			
	#How  to  return  two  objects  even  and  odd
# End  of  the  function	
n=input('enter string')
even,odd=even_odd(n) #How  to  read  a  string
print('even:',even)
print(len(even))
print('odd:',odd)#How  to  call  even_odd()  function
#How  to  print  the  results
'''
Write  a  function  to  remove  duplicate  characters  of  the  string  without  using  set

1) Let  input  be   RAMA  RAO
    What  is  the  output ? --->  RAM<space>O

2) out = ''  + 'R' = 'R' + 'A' = 'RA' + 'M' = 'RAM' + ' ' = 'RAM ' + 'O' = 'RAM O'

3) What  should  be  done  if  the  character  is  not  in  out  object ?  ---> Concatenate  the  character  to  out  object

4) What  should  be  done  if  the  character  is  already  in  out  object ?  ---> 	Ignore  the  character

5) Hint:  Use  not  in   operator
'''
def  remove(n):
	out=''
	for i in n: #How  to  return  string  without  duplicate  characters
		
		if i not in out:
			out=out+i
	return out
			
# End  of  the  function	
n=input('enter str:') #How  to  read   a  string
a=remove(n)
print(a)
#How  to  call  remove()  function
#How  to  print  the  result
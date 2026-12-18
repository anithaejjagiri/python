'''
Write   a  function  to  test  a  number  is  prime  (or)  not.
1) What  is  a  prime  number ?  --->  A  number  without  divisors  except  1  and  itself

2) Let  input  be  25
    What  is  the  range  of  divisors ? --->  i = 2 , 3 , 4 , 5 , 6 , .... 12

3) Let  input   be  11
    What  is   the  range  of  divisors ? ---> i = 2 , 3 , 4 , 5 

4) What  should  be  done  when  'i'  is  not  a  divisor  of  input  number ?  ---> Move  to  the  next  element  of  range  object

5) What  should  be  done  if  'i'  is  a  divisor  of  input  number ?  --->  return   False

6) What  should  be  done  if  there  are  no  divisiors  to  input  number  ? --->  return  True  outside  the  loop
'''
def   prime(n):
	for i in range(1,n//2 +1):
		if n%2==0:
			return False
	else:
		return True
		
	#return  True  when  'n'  is  prime  number  and  False  otherwise


#How  to  read  an  integer  number
n=int(input('enter num:'))
if n<2:
	print('Invalid  input')
elif prime(n):
	print('Prime  number')
else:
	print('Composite  number')
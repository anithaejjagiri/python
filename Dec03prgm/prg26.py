'''
Write  a   function  to  return  the  char  which  is  repeated  max  number  of   times

Input  :  RAMA RAO
Convert  input  to  set :   {'R' , 'A' , 'M' , ' ' , 'O'}

How  many  R's  are  in  the  string ?  --->  2

How  many  A's  are  in  the  string ?  ---> 3

How  many  M's  are  in  the  string ?  ---> 1

How  many  spaces  are  in  the  string ?  --->  1

How  many  O's  are  in  the  string ?  --->  1

ctr = 3

mode =  'A'

What  is  the   result ?  ---> 'A'
'''
def  mode(a):
	ctr=0
	b=set(a)
	for ch in b:
		freq=a.count(ch)
		if freq>ctr:
			ctr=freq
			mode=ch
	return mode
		
	#How  to  return  the  first  char  which  is  repeated  max  number  of  times
# End  of  the  function
a=input('enter str:') #How  to  read  string
print('char repeated max times:',mode(a))#How  to  call  mode()  function
#How  to  print  the  result
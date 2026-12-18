'''
(Tricky  program)
Write  a  function  to  determine  mode

1) What  is  mode ?  ---> The  element  which  is  repeated  maximum  number  of  times  in  the  list

2) Let  input  be  [12 , 20 , 18 , 15 , 10 ,  15 , 10 ,  15 ,  20 , 18 , 15 , 10 , 20 , 15 , 10]
    What  is  set(list) ?  --->	{12 , 20 , 18 , 15 , 10}
    How  many  times  is  first  element  12  repeated  in  the  list  ?  ---> 1
    How  many  times  is  2nd  element  20  repeated  in  the  list  ?  ---> 3
    How  many  times  is  3rd  element  18  repeated  in  the  list  ?  --->  2
    How  many  times  is  4th  element  15  repeated  in  the  list  ?  --->  5
    How  many  times  is  last  element  10  repeated  in  the  list  ?  --->  4
    What  is  the  mode  ?  --->  15

3) mode = 15
    ctr =  5
'''
def  mode(a):
	ctr=0
	b=set(a)
	for x in b:
		if a.count(x)>ctr:
			ctr=a.count(x)
			m=x
	return m
		
		
# End  of  the  function	
a = eval(input('Enter  List  :   '))
print('Mode : ' , mode(a))
'''
Write  a  function  to  merge  two  strings  to  form  a  new  string

1) Let  inputs  be    HYD   and   VAMSI
   What  is  the  output  ?  --->  HVYADMSI

             0     1    2
a  --->   H     Y    D

              0    1     2     3    4
b  --->    V    A    M    S    I


i       a[i]        b[i]          c
--------------------------------------------------------
                                    ''
0      'H'         'V'         '' + 'H' + 'V' =  'HV'      									

1      'Y'         'A'         'HV' + 'Y' + 'A' =  'HVYA'      									

2      'D'         'M'         'HVYA' + 'D' + 'M' =  'HVYADM'      									
--------------------------------------------------------
Concatenate  remainging  characters   of  the  other  string  to  object  'c'
What  is  the  final  result ?  --->  'HVYADMSI'
'''
def  merge(a,b):
	x=''
	for i in range(min(len(a),len(b))):
		x+=a[i]+b[i]
	return x #How  to  return  merge  of  the  two  strings
# End  of  the  function		
a=input('enter a:') #How  to  read  1st  string
b=input('enter b:') #How  to  read  2nd  string
print(merge(a,b)) #How  to  call  merge()  function

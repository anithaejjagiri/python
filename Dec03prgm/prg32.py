'''
Write  a  function  to  reverse  a  string  without  slice

1) Let  input  be   Hyd
    What  is  the  output ?  --->  dyH

2)   H       y      d
      -3     -2     -1

      i       a[-i]            b
    ---------------------------------------
                                ''
     1        'd'             '' + 'd' = 'd'								
     
	 2       'y'             'd' + 'y' = 'dy'								
	 
	 3       'H'             'dy' + 'H' = 'dyH'								
  ---------------------------------------------
'''
def  reverse(a):
	rev=''
	for i in range(len(a)):
	     rev=a[-i]+rev
	return rev
a=input('enter str:')
print('Reverse str:',reverse(a))
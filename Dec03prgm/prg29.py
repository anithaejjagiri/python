'''
Write  a  function  to  convert  time  string  into  seconds

1) Let  input  be  15 : 38 : 46
   What  is  the  output ? ---> 15 * 3600 + 38 * 60 + 46

2) What  is  the  range  of  hours ?  ---> 0  to  23
    What  is  the  range  of  minutes ? ---> 0  to  59
    What  is  the  range  of  seconds ?  ---> 0  to  59
'''
def  eval(a):
	b=a.split(':')
	h,m,s=b
	h,m,s=int(h),int(m),int(s)
	while h<0 or h>23 or m<0 or m>59 or s<0 or s>59:
		a = input('Invalid  time  ,  reenter :  ') 
		b=a.split(':')
		h,m,s=b
		h,m,s=int(h),int(m),int(s)
	return h*3600+m*60+s
a=input('enter time in format hh:mm:ss:')
print('equivalent sec:',eval(a))
		
	
'''
Write  a  program  to  print  full  pyramid
<4  spaces>*
<3  spaces>***
<2  spaces>*****
<1  space>*******
<0  spaces>*********

Input  is  number  of  lines
'''








n=int(input('How many lines? : '))
#i=chr(65)
for i in range(1,n+1):
	print(' '*(n-i)+'*'*(2*i-1))
	#print(' '*(n-i)+chr(65+i)*(2*i-1))
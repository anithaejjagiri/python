'''
Write  a  program  to  print  each  digit  of  the  number  in  words

Let  input  be  9247
What  is  the  output ?  ---> Nine  Two  Four  Seven
'''
def  words(str):
	a=['Zero','one','two','three','four','five','six','seven','eight','nine']
	res=''
	for i in str:
		res.append(a[int(i)])
		#if a[int(i)]==i:
	return ' '.join(res) #How  to  return  each  digit  of  number  in  words
# End  of  the  function	
str=input('enter num:') #How  to  read  number
b=words(str)#How  to  call  words()  function
print(b) #How  to  print  the  result
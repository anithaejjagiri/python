'''
Write  a  program  to  append  'ing'  to  input  string.
Append  'ly'  to  the  string  if  the  string  already  ends  with  'ing'.
Leave  the  string  unchanged  if  string  has  lessthan  three  characters

1) What  is  the  output  if  input  is  'interest' ?  ---> interesting

2) What  is  the  output  if  input  is  'interesting' ? ---> interestingly

3) What  is  the  output  if  input  is  Hi ?  ---> Hi  itself
'''
def  f1(a):
	if len(a)<3:
		return a
	if a.endswith('ing'):
		return a+'ly'
	return a+'ing'
a=input('enter str:')
print('res:',f1(a))

	
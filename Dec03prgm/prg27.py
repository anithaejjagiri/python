'''
Write  a  program  to  replace  every  occurance  of  first  character  in  the  string  with  '*'  except  first  character

Let  input  be  'babble'
What  is  the  output ?  ---> ba**le
'''
def  replace(n):
	try:
		firstchar=n[0]
		return firstchar+n[1:].replace(firstchar,'*')
	except:
		return ''
n=input('enter str:')
print('res:',replace(n))
		
		
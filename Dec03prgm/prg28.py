'''
Write  a  program  to  evaluate  an  expression  which  contains  only  +  symbols
Let  input  be  23 + 456 + 7 + 8912

Print  the  sum

Hint:  Use  split()  method
'''
def  evaluate(a):
	try:
		sum=0
		list=a.split('+')
		for x in list:
			sum+=eval(x)
		return sum
	except:
		return 'invalid expression'
a=input('enter expression:')
print('sum:',evaluate(a))
	
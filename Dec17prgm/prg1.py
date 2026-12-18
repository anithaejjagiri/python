'''
Write  a  program  to  print  distinct  vowels  of  the  string  by  using  set

1) Let  input  be  RamA  Rao
    What  is  the  output  ?  --->  AO  (case  is  ignored)

2) Both  input  and  output  are  strings
'''
def  vowels(str):
	
	b=str.upper()
	
	c=set()
	for ch in b:
		if ch in {'A','E','I','O','U'}:
			c.add(ch)
	return ''.join(sorted(c))
str=input('enter:')
print(vowels(str))


def vowels(str):
	b=set(str.upper())
	c=''
	for i in b:
		if i in 'AEIOU':
			c+=i
	return c
str=input('enter:')
print(vowels(str))

			
			
			
			
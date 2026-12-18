'''
Write  a  function  to  return  distinct  vowels  of  the  string  without  using  set

1) Let  input  be   RaMA  rAo
    What  is  the  output ?  ---> AO

2) Same  as   prog12a  with  minor  changes

3) What  does  'hyd' . upper()  do ? ---> Returns  'HYD'

def distinct_vowels(a):
	b=''
	a=a.upper()
	for ch in a:
		if ch in 'AEIOU' and ch not in b:
			b+=ch
			
	return b #How  to  return  string  with  distinct  vowels
 End  of  the  function
a=input('enter input:')
print(distinct_vowels(a))
How  to  read  mixed  case  string  
How  to  call  distinct_vowels()  function
How  to  print  the  result'''



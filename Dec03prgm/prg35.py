'''
Write  a  program  to  sort  string  such  that  alphabets  in  alphabetical  order  and  digits  in  ascending  order

Let  input  be  Z9K3PA7D51
What  is  the  output ?  ---> ADKPZ13579

1)What  is  the  result  after  input  is  sorted ?  --->  '13579ADKPZ'

2) alpha = '' + 'A' + 'D' + 'K' + 'P' + 'Z'
    digit = '' + '1' + '3' + '5' + '7' + '9'

3) What  is  the  result  after  alpha  and  digit  are  concatenated ?  ---> 'ADKPZ13579'
'''
def  alpha_digit(a):
		digit=alpha=''
		b=sorted(a)
		for ch in b:
			if ch.isalpha():
				alpha+=ch
			if ch.isdigit():
				digit+=ch
		return digit+alpha
a=input('enter str:')
print('sorted:',alpha_digit(a))
			
		
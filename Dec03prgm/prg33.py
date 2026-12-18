'''
Write  a  program  to  reverse  each  word  of  the  sentence

1) Let  input  be  Hyd  is  green  city
    What  is  the  output ?  ---> dyH si neerg ytic

2) Hint: Use  for  each  loop  and  also  slice
'''
def  rev_each_word(a):
	rev=''
	words=a.split()
	for ch in words:

		rev=rev+str(words[::-1])+''
	return rev
a=input('enter input:')
print(rev_each_word(a))
		
	
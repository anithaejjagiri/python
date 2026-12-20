'''
(Home  work)
Write  a  program  to  determine  frequency  of  each  vowel  in  the  string  in  alphabetical  order (Ignoring  the  case)

Let  input  be  RamA    raO
What  is  the  output ?  --->  {'A' : 3 , 'O' : 1}
'''
def  freq_vowel(str):
	str=str.upper()
	freq={}
	for x in sorted(set(str)):
		if x in 'AEIOU':
			freq[x]=str.count(x)
	return freq
str=input('enter:')
print(freq_vowel(str))
			
			
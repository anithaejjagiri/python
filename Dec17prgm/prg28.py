'''
(Home  work)
Write  a  program  to  determine  frequency  of  each  alphabet  in  the  string   in  alphabetical  order
(ignoring  the  case)

Let  input  be   RamA raO
What  is  the  output ?  --->  {'A' : 3 , 'M' : 1 , 'O' : 1 , 'R' : 2}  in  alphabetical  order
'''
def   frequency(str):
	dict={}
	for i in str.upper():
		if i.isalpha() :
			if i not in dict:
				dict[i]=1
			else:
				dict[i]+=1
	return dict
str=input('enter:')
print(frequency(str))
			
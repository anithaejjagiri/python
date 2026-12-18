'''
Write  a  function  to  test  a  string  is  palindrome  (or)  not

What  is  a  palindrome  string  ?  ---> Input  string  and  reverse  string  should  be  the  same
'''
def  palin(n):
	n=n.lower()
	rev=''
	for ch in n:
		rev=ch+rev
	if rev==n:
		return True
	
	return False # when  string  is  palindrome  and  False  otherwise
'''	
1) palin('rama')  --->  false

2) palin('madam')  --->  true
'''
n=input('enter string:') #How  to  read  string
x=palin(n) #How  to  call  palin()  function
print(x) #How  to  print  palindrome  (or)  not  palindrome  message
str=(input('Enter any expression terminated by = :'))
a=eval(str[0])
op=str[1]
i=2
while op!='=':
	b=eval(str[i])
	match op:
		case '+':
			a+=b
		case '-':
			a-=b
		case '*':
			a*=b
		case '/':
			a/=b
	i+=1
	op=str[i]
	i+=1
print(a)
			

	



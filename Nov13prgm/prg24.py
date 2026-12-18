'''x=eval(input("enter input1="))
y=eval(input("enter input2="))
z=eval(input("enter input3="))
if x>y and x>z:
	print('largest number:',x)
elif y>x and y>z:
	print('largest number:',y)
else:
	print('largest number:',z)'''
	
	

a = int(input("Enter 1st number : "))
b = int(input("Enter 2nd number : "))
c = int(input("Enter 3rd number : "))

if a > b and a > c: 
	print('Largest number = ',a)
else:
	if b > c:
		print("Largest number =", b)
	else:
		print("Largest number =", c)

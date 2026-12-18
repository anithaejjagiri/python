# Write   a  program  to  print  month  name  for  input  month  number  by  using  if  and  elif  (Home  work)
'''import calendar
month=int(input('enter month number='))'''

'''n = int(input("Enter month number : "))

months = ['January', 'February', 'March', 'April', 'May', 'June',
          'July', 'August', 'September', 'October', 'November', 'December']

if 1 <= n <= 12:
    print(months[n-1])
else:
    print("Invalid month number")'''
	
try:
	
	n = int(input("Enter month number : ")) 


	if n == 1:
		print("January")
	elif n == 2:
		print("February")
	elif n == 3:
		print("March")
	elif n == 4:
		print("April")
	elif n == 5:
		print("May")
	elif n == 6:
		print("June")
	elif n == 7:
		print("July")
	elif n == 8:
		print("August")
	elif n == 9:
		print("September")
	elif n == 10:
		print("October")
	elif n == 11:
		print("November")
	elif n == 12:
		print("December")
	else:
		print("Invalid month number")
		
except:
	print("input should be int")



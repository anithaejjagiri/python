x,y=eval(input("enter a tuple of (x-coordinate,y-cooradinate)="))
 

#x = float(input("Enter x coordinate : "))
#y = float(input("Enter y coordinate : "))

if x > 0 and y > 0: 
	print("1st Quadrant")
elif x < 0 and y > 0:
	print("2nd Quadrant")
elif x < 0 and y < 0:
	print("3rd Quadrant")
elif x > 0 and y < 0: 
	print("4th Quadrant")
elif x != 0 and y == 0: 
	print("X-axis")
elif x == 0 and y != 0: 
	print("Y-axis")
elif x == 0 and y == 0: 
	print("Origin")
else: 
	print("Invalid point")


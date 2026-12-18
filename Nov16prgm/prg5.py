x,y=eval(input("Enter a tuple of (x co=ordinate, y co-ordinate):"))
r=float(input("enter radius:"))
import math
dist= math.sqrt(x**2+y**2)
if dist > r:
	print("Point is outside the circle")

elif dist < r:
	print("Point is inside the circle")

else:
	print("Point is on the circle")


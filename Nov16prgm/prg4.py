'''
Write  a  program  to  determine  roots  of  a  quadtratic  equation  a * x ^ 2 + b * x + c = 0  where  a  ! = 0

1) What  is  the  value  of  discriminant ?  ---> b ^ 2 - 4ac

2) What  are  the  roots  called  if  disc > 0 ?  ---> Real  and  distinct
     What  is  the  formula  for  root1  ?  ---> (-b + sqrt(disc)) / 2a
     What  is  the  formula  for  root2 ?  ---> (-b - sqrt(disc)) / 2a

3) What  are  the  roots  called  if  disc  is  0 ?  ---> Real  and  same
     What  is  the  formula  for  root  ?  ---> -b / 2a

4) What  are  the  roots  called  if  disc < 0 ?  ---> Complex  (or)  Imaginary  roots
     What  is  the  formula  for  real  part ?  ---> -b / 2a
	 What  is  the  formula  for  imag  part ?  ---> sqrt(-disc) / 2a
	 What  is  root1  if  real  part  is  3  and  imag  part  is  4 ?  ---> 3 + 4j
	 What  is  root2  if  real  part  is  3  and  imag  part  is  4 ?  ---> 3 - 4j
'''

a = float(input("Enter value of a: "))
b = float(input("Enter value of b: "))
c = float(input("Enter value of c: "))
import math
if a == 0:
	print("Value of a cannot be zero")

if a != 0:
	disc=(b**2)-(4*a*c)
	   
	if disc>0:
			print("real and distinct")
			print(f"root1: {(-b+math.sqrt(disc))/(2*a):.2f}")
			print('root2:',(-b-math.sqrt(disc))/(2*a))
	elif disc==0:
			print("real and same")
			print("root1:",-b/(2*a))
	elif disc<0:
			print('complex or imaginary roots')
			real= -b/(2*a)
			imag= math.sqrt(-disc)/(2*a)
			root1=complex(real,imag)
			root2=complex(real,-imag)
			print('Root1:',root1)
			print('Root2:',root2)
			
			#print("Root1:", real, "+", abs(imag), "j")
			#print("Root2:", real, "-", abs(imag), "j")
			
else:
	print("It is not a quadratic equation")

	
	

	

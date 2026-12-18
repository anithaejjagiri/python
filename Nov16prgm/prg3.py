'''
Write  a  program  to  determine  three  sides  form  a  triangle  or  not

1) Find  area  if  it  is  an  equilateral  triangle
    What  is  an  equilateral  triangle ?  ---> All  the  three  sides  should  be  same
    What  is  the  area  of  equilateral  triangle ?  --->  sqrt(3) / 4 * a ^ 2

2) Find  perimeter  if  it  is  an  isosceles  triangle
    What  is  an  isoscles  triangle ?  ---> Any  two  sides  are  same
    What   is  the  perimeter  of  isoscles  triangle ?  ---> a + b + c

3) Find  both  if  it  is  scalene  triangle
    What  is  a  scalene  triangle ?  ---> All  the  three  sides  are  different
    What  is  the  area  of  scalene  triangle ?  ---> sqrt(s * (s - a) * (s - b) * (s - c))
	What  is  the  value  of  's'  ?  ---> (a + b + c) / 2
    What   is  the  perimeter  of  scalene  triangle ?  ---> a + b + c

4) What  is  the  qualification  of  triangle  ?  ---> Sum  of  every  two  sides  should  be  >  3rd  side

5) Hint: Use  nested  if
'''



import math

a = float(input("Enter 1st side: "))
b = float(input("Enter 2nd side: "))
c = float(input("Enter 3rd side: "))

if a+b>c and b+c>a and a+c>b:

    if a==b==c:
        print("Equilateral triangle")
        print(f"Area: {(math.sqrt(3)/4)*(a**2):.2f}")

    elif a==b or a==c or b==c:
        print("Isosceles triangle")
        print("Perimeter:", a+b+c)

    else:
        print("Scalene triangle")
        s = (a+b+c)/2
        print(f"Area: {math.sqrt(s*(s-a)*(s-b)*(s-c)):.2f}")
        print("Perimeter:", a+b+c)

else:
    print("It is not a triangle")

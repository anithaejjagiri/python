#  Tricky  program
# Find  outputs (Home  work)
def    f1(a , b , c):
	return  a + b * c
#end  of  the  function
print(f1(3 , 4 , 5)) #3+4*5=23
print(f1(*[6 , 7 , 8]))#unpacking the list 6+7*8=62
#print(f1([6 , 7 , 8]))#Error due tuple has only one arg list but we need 3
print(f1(*{1 : 2 , 3 : 4 , 5 : 6}))#Dict is unpacking it take keys not values 1+3*5=16
print(f1(**{'c' : 2 , 'b' :  4 , 'a' : 6}))#6+4*2
#print(f1({'c' : 2 , 'b' :  4 , 'a' : 6}))#error
print({**{'c' : 2 , 'b' :  4 , 'a' : 6}})#dict unpacking {'c':2,'b':4,'a':6}
#print(f1(**{'c' : 2 , 'a' : 4 , 'x' : 6}))#error function does not have x
#print(**{'c' : 2 , 'b' :  4 , 'a' : 6})#error print() does not accept keyword arg
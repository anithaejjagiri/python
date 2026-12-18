# Find  outputs
def   f1(a = 'Hyd' , b = []):
	a += "Sec"
	b += [1 , 2 , 3]
	print('a :  ' , a)
	print('b :  ' , b)
# End of the function
print('Default Values  :  ' , f1 . __defaults__)#('Hyd',[])
f1()#(HydSec) ([1,2,3])
print('Default Values  :  ' , f1 . __defaults__)#(Hyd ,[1,2,3])
f1()#(HydSec) ([1,2,3,1,2,3])
print('Default Values  :  ' , f1 . __defaults__)#(Hyd ,[1,2,3,1,2,3])
f1()#(HydSec) ([1,2,3,1,2,3,1,2,3])
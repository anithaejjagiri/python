# Find  outputs (Home  work)
def   f1(x , a = []):
	a . append(x)
	print('List :  ' ,  a)
#end  of  the  function
print('__defaults__  :  ' , f1.__defaults__)#([],)
f1(3)#[3]
print('__defaults__  :  ' , f1.__defaults__)#([3],)
f1(4 , [1 , 2 , 3])#[1,2,3,4]
print('__defaults__  :  ' , f1.__defaults__)#([3],)
f1(9)#([3,9])
print('__defaults__  :  ' , f1.__defaults__)#([3,9],)
f1(40 , [10 , 20 , 30])#[10,20,30,40]
print('__defaults__  :  ' , f1.__defaults__)#([3,9],)
f1(5)#[3,9,5]
print('__defaults__  :  ' , f1.__defaults__)#([3,9,5],)
f1([6 , 7 , 8])#[3,9,5,[6,7,8]
print('__defaults__  :  ' , f1.__defaults__)#([3,9,5,[6,7,8]],)
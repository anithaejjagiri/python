# Find  outputs
list = [25 , 10.8 , 'Hyd' ,  True]
x , *y = list
print('x : ' , x)#25
print('y : ' , y)#[10.8 , 'Hyd' ,  True]
*p , q = list
print('p : ' , p)#  [25, 10.8, 'Hyd']
print('q : ' , q)#True
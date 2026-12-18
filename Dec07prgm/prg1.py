#  (Home  work)
# What  are  the  outputs  if  input  is   [25 , 10.8 , 'Hyd' , True]   
a = input('Enter  list  :  ')
print(type(a))#<class 'str'>
print(a)#[25 , 10.8 , 'Hyd' , True] 
b = eval(a)
print(b)#[25, 10.8, 'Hyd', True]
print(type(b))#<class 'list'>
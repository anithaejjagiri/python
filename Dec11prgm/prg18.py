# What  are  the  outputs  if  input  is  {10 , 20 , 15 , 18 , 20 , 12 , 18}
a = input('Enter  Set  :  ')
print(a)#{10 , 20 , 15 , 18 , 20 , 12 , 18}
print(type(a))#<class 'str'>
b = eval(a)
print(b)#{18, 20, 10, 12, 15}
print(type(b))#<class 'set'>
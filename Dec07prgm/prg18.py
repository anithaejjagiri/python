#  Find  outputs (Home  work)
a = range(4 , 10 , 2)
b = list(a)#[4,6,8]
print(b)
print(type(b))#<class 'list'>
a = list('Vamsi')
print(a)#['V','a', 'm', 's', 'i']
a = list()
print(a)#[]
a = {25 , 10.8 , 'Hyd' , True}
print(list(a)) # [25, 10.8, 'Hyd', True]
print(list(25))#error
print(list(10.8))#error
print(list(True))#error
print(list(None))#error


'''
list()  function
-----------------
1) What  does  list(sequence)  do ?  ---> Converts  sequence  to  list  and  returns  list

2) What  does  list(no-args)  do ?  ---> Returns  an  empty  list

3) What  does  list(non-sequence)  do ?  ---> Raises  error
'''
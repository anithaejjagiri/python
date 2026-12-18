# list()  function  demo  program
a = list('Hyd')
print(a)
print(type(a))
print(len(a))
b = (10 , 20 , 15 , 18)
print(list(b))
print(list(range(5)))
#print(list(25))


'''
list()  function
-----------------
1) What  does  list(sequence)  do ?  ---> Converts  sequence  to  list

2) Is  list(non-sequence)  valid ?  ---> No  becoz  list()  function  expects  sequence  only

3) What  does  list(No-args)  do ?  ---> Returns  an  empty  list  i.e.  []

4) Finally  list()  function  does  typecasting
'''
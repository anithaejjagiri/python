# tuple()  function  demo  program  (Home  work)
a = tuple('Hyd')
print(a)
print(type(a))
print(len(a))
b = [10 , 20 , 15 , 18]
print(tuple(b))
print(tuple(range(5)))
#print(tuple(25))


'''
tuple()  function
-------------------
1) What  does  tuple(sequence)  do ?  --->  Converts  sequence  to  tuple

2) Is  tuple(non-sequence)  valid ?  --->  No  becoz  tuple()  function  expects  sequence

3) What  does  tuple(No-args)  do ?  --->  Returns  an  empty  tuple
'''
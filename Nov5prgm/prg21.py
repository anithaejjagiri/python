#  set()  function demo  program
a = set('Rama rAo')
print(a)
print(len(a))
print(set([10 , 20 , 15 , 20]))
print(set((25 , 10.8 , 'Hyd' , 10.8)))
print(set(range(10 , 20 , 3)))
#print(set(25))
#print(set([25 , 10.8 , [] , 'Hyd']))


'''
set()  function
-----------------
1) What  does  set(sequence)  do ?  --->  Converts  sequence  to  set

2) Is  set(non-sequence)  valid ?  ---> No  becoz  set()  function  expects  sequence

3) What  does  set(No-args)  do ?  --->  Returns  an  empty  set
'''
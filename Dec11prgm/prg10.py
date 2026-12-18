# tuple()  function  demo  program   (Home  work)
a = range(100 , 150 , 10)
b = tuple(a)#(100.110,120,130,140)
print(b)
print(type(b))#<class 'tuple'>
c = [10 , 20 , 15, 18]
d = tuple(c)#(10 , 20 , 15, 18)
print(d)
e = tuple('Vamsi')
print(e)#('V','a','m','s','i')
print(tuple(25))#error
print(tuple())#()


'''
tuple()  function
--------------------
1) What  does  tuple(sequence)  do  ?  ---> Converts  sequence  to  tuple

2) What  does  tuple(No-args)  do  ?  ---> Returns  an  empty  tuple

3) Is  tuple(non-sequence)  valid ?  ---> No  becoz  tuple()  function  expects  sequence  but  non-sequence  is  passed

4) How  many  arguments  can  tuple()  function  have ?  ---> 1 (or)  none  but  not  more  than  one
'''
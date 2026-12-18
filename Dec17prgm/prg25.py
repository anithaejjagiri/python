#  items()  method  demo  program
a = {10 : 'Hyd' , 20 : 'Sec' , 15 : 'Cyb' , 18 : 'Pune'}
b = a . items()
print(b)#dict_items([(10, 'Hyd'), (20, 'Sec'), (15, 'Cyb'), (18, 'Pune')])
print(type(b))#class 'dict_items'>
for  x   in   b:
        print(x)#
for  x , y   in  b:
        print(x , y , sep = ' ... ')'''10 ... Hyd
20 ... Sec
15 ... Cyb
18...Pune'''




'''
1) What  does  items()  method  do  --->  Returns  dict_items  object  which  has  list  of  tuples

2) What  are  the  two  elements  of  each  tuple ?  --->  (key , value)'''
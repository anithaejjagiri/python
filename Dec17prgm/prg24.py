# values()  method  demo  program
a = {10 : 'Hyd' , 20 : 'Sec' , 15 : 'Cyb' , 18 : 'Pune'}
b = a . values()#dict_values(['Hyd', 'Sec', 'Cyb', 'Pune'])
print(b)
print(type(b))#<class 'dict_values'>
for  x   in   b:
	print(x)#Hyd
            '''Sec
            Cyb
            Pune'''




'''
1) What  does  values()  method  do  --->  Returns  dict_values  object  which  has  list  of  all  the  dictionary  values'''
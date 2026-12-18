# Find  outputs  (Home  work)
a = {25 , 10.8 , 'Hyd' , True}
tpl = (10 , 20 , 30)
print(a)#{25 , 10.8 , 'Hyd' , True}
print(id(a))#Address
a . add(tpl)
a . add('Sec')
print(a)#{True, 'Sec', 10.8, 'Hyd', (10, 20, 30), 25}
print(id(a))#
print(len(a))#6
a . add([100 , 200 , 300])#error
a . add(set())#error
a . add({ })#error
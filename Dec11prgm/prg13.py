# How  to  delete  an  element  of  tuple ?   (Home  work)
a  = 10 , 20 , 30 , 40 , 50
#    0     1      2     3      4
#a . remove(30)#error
#del  a[2]#error
#a . pop(2)#error
print(a)#(10 , 20 , 30 , 40 , 50)
print(id(a))#address
b=list(a)
b.remove(30)
a=tuple(b)
#How  to  remove  30  from  tuple  'a'
print(a)
print(id(a))